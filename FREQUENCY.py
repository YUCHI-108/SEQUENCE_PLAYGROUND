SEQ1=input("ENTER THE FIRST SEQUENCE::")
count_A=SEQ1.count("A")
count_T=SEQ1.count("T")
count_G=SEQ1.count("G")
count_C=SEQ1.count("C")
maxcount=0
maxfreq=""
if maxcount<count_A:
	maxcount=count_A
	maxfreq="A"
if maxcount<count_T:
	maxcount=count_T
	maxfreq="T"
if maxcount<count_G:
	maxcount=count_G
	maxfreq="G"
if maxcount<count_C:
	maxcount=count_C
	maxfreq="C"
if count_A==count_T==count_G==count_C:
	print("ALL NUCLEOTIDE HAVE SAME FREQUENCY")
else:
	print("THE NUCLEOTIDE WITH HIGHEST FREQUENCY IS",maxfreq,"WITH FREQUENCY OF",maxcount)
