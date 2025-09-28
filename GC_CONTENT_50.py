SEQ1=input("ENTER THE FIRST SEQUENCE::")
SEQ2=input("ENTER THE SECOND SEQUENCE::")
SEQ3=input("ENTER THE THIRD SEQUENCE::")
GC1=((SEQ1.count("G")+SEQ1.count("C"))/(len(SEQ1)))*100
GC2=((SEQ2.count("G")+SEQ2.count("C"))/(len(SEQ2)))*100
GC3=((SEQ3.count("G")+SEQ3.count("C"))/(len(SEQ3)))*100
if GC1>=50:
	print(SEQ1,GC1) 
if GC2>=50:
	print(SEQ2,GC2)
if GC3>=50:
	print(SEQ3,GC3)
else:
	print("CAN'T BE DETERMINED")
