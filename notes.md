26 Nov - Zach - First Mesh and domain #11

First Mesh is proposed. See baseCase/MESH.md for the dimensions, boundry names and names


27 Nov - Olgar and Adrien - review on First Mesh and domain #11

- We need to use adaptive meshing? around the obstacle since the geometry is not uniform, the meshing
SimpleGrading doesnt work we think.

Domain size justification:

- Domain size is adpoted using the papers recommendations for the similar geometries
https://www.tandfonline.com/doi/pdf/10.1080/19942060.2020.1844805?utm_source=chatgpt.com. 

Can be found under baseCase/figures/Proposed_new_domain_jpeg 

- Blockage check is done and found that =  Height of the deck / z domain x 100 = 9.4 / 300 x 100 = 3.13%. 
This blockage ratio is below the 5% maximum specified for bridge virtual wind-tunnel 
simulations in JTG/T 3360-01-2018 (Appendix D, Clause D.2.1). https://xxgk.mot.gov.cn/2020/jigou/glj/202006/P020230330569591490998.pdf?utm_source=chatgpt.com

- After we run the sim, we can observe at the downstream the shedding periods and its common practie to observe few 
shedding cycles. (WE NEED TO CONFIRM THAT LATER )