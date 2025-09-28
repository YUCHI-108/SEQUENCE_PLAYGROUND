newl=[]
with open("A0A1B0GTW7.fasta","r") as fin:
	fc=fin.readlines()
	print(fc)
	for l in range(0,len(fc),+1):
		r=fc[l].maketrans("","","\n")
		p=fc[l].translate(r)
		print(p)
		newl.append(p)
with open("NEWA0A1B0GTW7.fasta","w") as fout:
	fout.writelines(newl)
#REQUIRED A0A1B0GTW7.fasta
