SEQ1=input("ENTER THE FIRST SEQUENCE::")
SEQ2=input("ENTER THE SECOND SEQUENCE::")
SEQ3=input("ENTER THE THIRD SEQUENCE::")
SEQ4=input("ENTER THE FOURTH SEQUENCE::")
SEQ5=input("ENTER THE FIFTH SEQUENCE::")
maxl=0
longseq=""
if maxl<len(SEQ1):
	maxl=len(SEQ1)
	longseq=SEQ1
if maxl<len(SEQ2):
	maxl=len(SEQ2)
	longseq=SEQ2
if maxl<len(SEQ3):
	maxl=len(SEQ3)
	longseq=SEQ3
if maxl<len(SEQ4):
	maxl=len(SEQ4)
	longseq=SEQ4
if maxl<len(SEQ5):
	maxl=len(SEQ5)
	longseq=SEQ5
if (len(SEQ1)==len(SEQ2)==len(SEQ3)==len(SEQ4)==len(SEQ5)):
	print("ALL THE SEQUENCES ARE OF EQUAL LENGTH")
else:
	print("LONGEST SEQUENCE IS",longseq,"AND IT'S LENGTH IS",maxl)
