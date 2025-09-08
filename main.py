import matplotlib.pyplot as plt
species=('Rose',"Setosa","Neuro")
counts=[35,67,82]
plt.bar(species,counts,color=['red','green','blue'])
plt.xlabel("Flower Species")
plt.ylabel("Count")
plt.show()