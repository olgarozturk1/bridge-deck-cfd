"""Bridge CFD post-processing: OpenFOAM forces and forceCoeffs."""
import argparse
import json
import sys
import shlex
from pathlib import Path
import re
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

NUM = r'[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?'
LABELS = {'Drag_N':'Drag force (N)', 'Lift_N':'Lift force (N)', 'Cd':'Drag coefficient (dimensionless)', 'Cl':'Lift coefficient (dimensionless)'}

def read(root, names, coefficients=False):
    paths = [p for p in root.rglob('*') if p.is_file() and p.name in names]
    rows = {}
    for p in sorted(paths, key=lambda p: float(p.parent.name)):
        restart = float(p.parent.name)
        rows = {t:v for t,v in rows.items() if t < restart}
        header = None
        for line in p.read_text().splitlines():
            line = line.strip()
            if line.startswith('#'):
                fields = line[1:].split()
                if fields and fields[0].lower() == 'time': header = fields
                continue
            if not line: continue
            v = list(map(float, re.findall(NUM, line)))
            if not v or not np.isfinite(v).all(): raise ValueError(f'Invalid row: {p}: {line}')
            if coefficients:
                if header is None or len(header) != len(v): raise ValueError(f'Unrecognised coefficient header: {p}')
                d = dict(zip(header, v)); rows[v[0]] = [d['Cd'], d['Cl']]
            else:
                f = np.array(v[1:]).reshape(-1,3)
                if p.name == 'force.dat':
                    # Separate force file: total, pressure, viscous, optional porous.
                    if len(f) not in (3,4): raise ValueError(f'Unsupported separate force layout: {p}')
                    total, pressure, viscous = f[:3]
                    porous = f[3] if len(f)==4 else np.zeros(3)
                    if not np.allclose(total, pressure+viscous+porous, rtol=1e-4, atol=1e-5): raise ValueError(f'Force contributions do not sum to total: {p}')
                else:
                    if len(f) not in (4,6): raise ValueError(f'Unsupported combined force layout: {p}')
                    pressure, viscous = f[:2]
                    porous = f[2] if len(f)==6 else np.zeros(3)
                    total = pressure+viscous+porous
                rows[v[0]] = [total[0],total[2],pressure[0],pressure[2],viscous[0],viscous[2],porous[0],porous[2]]
    if not rows: raise ValueError(f'No usable output in {root}')
    cols = ['Cd','Cl'] if coefficients else ['Drag_N','Lift_N','PressureDrag_N','PressureLift_N','ViscousDrag_N','ViscousLift_N','PorousDrag_N','PorousLift_N']
    return pd.DataFrame.from_dict(rows,orient='index',columns=cols).sort_index().rename_axis('Time_s')

def estimate_shedding(times, fluctuations, height, speed):
    """Estimate the period between rising crossings of the window mean Cl."""
    crossings = []
    for t0, t1, y0, y1 in zip(times, times[1:], fluctuations, fluctuations[1:]):
        if y0 < 0 <= y1:
            crossings.append(t0 - y0 * (t1 - t0) / (y1 - y0))

    cycles = max(0, len(crossings) - 1)
    result = dict(complete_cycles=cycles, period_s=None, frequency_hz=None, St_H=None)
    if (max(fluctuations) - min(fluctuations)) / 2 < 0.001:
        result['status'] = 'Lift amplitude below P05 screening threshold (0.001)'
    elif cycles < 2:
        result['status'] = 'Fewer than two complete cycles in the selected window'
    else:
        period = float((crossings[-1] - crossings[0]) / cycles)
        result.update(status='Estimate', period_s=period, frequency_hz=1 / period,
                      St_H=height / (speed * period))
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('case',type=Path); p.add_argument('--start',type=float); p.add_argument('--end',type=float)
    for name,default in [('area',9.4),('height',9.4),('rho',1.23),('speed',25),('depth',1),('span',700),('atol',1e-4),('rtol',1e-3)]: p.add_argument('--'+name,type=float,default=default)
    p.add_argument('--out',type=Path,default=Path('plots')); a=p.parse_args()
    if any(not np.isfinite(x) or x<=0 for x in (a.area,a.height,a.rho,a.speed,a.depth,a.span)): p.error('Reference parameters must be finite and positive')
    if any(not np.isfinite(x) or x<0 for x in (a.atol,a.rtol)): p.error('Tolerances must be finite and nonnegative')
    root=a.case/'postProcessing'; f=read(root/'forces',{'forces.dat','force.dat'}); c=read(root/'forceCoeffs',{'forceCoeffs.dat','coefficient.dat'}, True)
    lo=max(f.index.min(),c.index.min()); hi=min(f.index.max(),c.index.max())
    start=lo if a.start is None else a.start; end=hi if a.end is None else a.end
    if not lo<=start<end<=hi: p.error('Averaging window must lie within both data series and have positive duration')
    preliminary=a.start is None or a.end is None
    if preliminary: print('WARNING: preliminary averaging window; inspect transient behaviour before reporting design loads.')
    a.out.mkdir(parents=True,exist_ok=True)
    qA=.5*a.rho*a.speed**2*a.area; shared=f.join(c,how='inner'); checks=[]
    for force,coef in [('Drag_N','Cd'),('Lift_N','Cl')]:
        predicted=shared[force]/qA; observed=shared[coef]; err=(predicted-observed).abs()
        status='NO_MATCH' if shared.empty else ('PASS' if np.allclose(predicted,observed,atol=a.atol,rtol=a.rtol) else 'FAIL')
        checks.append(dict(quantity=coef,status=status,matched_samples=len(shared),force_samples=len(f),coefficient_samples=len(c),max_absolute_error=None if shared.empty else float(err.max())))
        print(checks[-1])
    stats=[]
    for df,cols in [(f,['Drag_N','Lift_N']),(c,['Cd','Cl'])]:
        for col in cols:
            t=df.index.to_numpy(); y=df[col].to_numpy(); x=np.r_[start,t[(t>start)&(t<end)],end]; z=np.interp(x,t,y); dt=np.diff(x)
            mean=np.sum(dt*(z[:-1]+z[1:])/2)/(end-start); w=z-mean
            if col == 'Cl':
                shedding = estimate_shedding(x, w, a.height, a.speed)
                if shedding['St_H'] is None:
                    print(f"Strouhal number unavailable: {shedding['status']}")
                else:
                    print(f"St_H = {shedding['St_H']:.5g}, f = {shedding['frequency_hz']:.5g} Hz "
                          f"over {shedding['complete_cycles']} complete cycles")
            rms=np.sqrt(np.sum(dt*(w[:-1]**2+w[:-1]*w[1:]+w[1:]**2)/3)/(end-start))
            stats.append(dict(case=a.case.name,quantity=col,unit='N' if col.endswith('_N') else '1',start_s=start,end_s=end,mean=mean,rms_fluctuation=rms,minimum=z.min(),maximum=z.max(),mean_full_span_N=mean*a.span/a.depth if col.endswith('_N') else None,preliminary=preliminary))
            fig,ax=plt.subplots(figsize=(9,4)); ax.plot(t,y,label=LABELS[col]); ax.axvspan(start,end,alpha=.15,label='Averaging window'); ax.hlines(mean,start,end,linestyles='--',label=f'Mean = {mean:.4g}'); ax.set(xlabel='Simulation time (s)',ylabel=LABELS[col],title=a.case.name); ax.grid(alpha=.25); ax.legend(); fig.tight_layout(); fig.savefig(a.out/f'{col}.png',dpi=300); plt.close(fig)
    f.to_csv(a.out/'forces.csv'); c.to_csv(a.out/'coefficients.csv'); pd.DataFrame(stats).to_csv(a.out/'summary.csv',index=False)
    pd.DataFrame(checks).to_csv(a.out/'validation.csv',index=False)
    metadata=dict(case=str(a.case),command=shlex.join([sys.executable,*sys.argv]),rho=a.rho,speed=a.speed,area=a.area,height=a.height,depth=a.depth,span=a.span,qA=qA,start_s=start,end_s=end,preliminary=preliminary,full_span_assumption='Uniform loading along span',atol=a.atol,rtol=a.rtol)
    metadata['shedding'] = shedding
    for name,df in [('force',f),('coefficient',c)]:
        d=np.diff(df.index); metadata[name+'_sampling_dt_s']={'min':float(d.min()),'median':float(np.median(d)),'max':float(d.max())} if len(d) else None
    (a.out/'metadata.json').write_text(json.dumps(metadata,indent=2))
    return 0 if all(c['status']=='PASS' for c in checks) else 2
if __name__=='__main__': sys.exit(main())
