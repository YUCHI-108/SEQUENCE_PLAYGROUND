def compdna(dna):
	dna=DNA_seq.lower()
	newdna=dna.replace("a","T").replace("t","A").replace("g","C").replace("c","G")
	print("COMPLEMENTARY DNA SEQUENCE::",newdna)
DNA_seq=input("ENTER A DNA SEQUNCE::")
compdna(DNA_seq)	
