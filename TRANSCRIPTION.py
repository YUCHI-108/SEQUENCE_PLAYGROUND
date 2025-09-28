n=input("ENTER THE mrna SEQUENCE::")
protein=""
mrna=""
f=n.find("AUG")
if f!=-1:
	n2=n[f:]
	x=0
	while x<len(n2):
        	for i in range(x,len(n2),3):
        		codons=n2[i:i+3]
        		if(len(codons)==3):
        			mrna+=codons
        	x+=1
	for j in range(0,len(mrna),3):
		codon=mrna[j:j+3]
		if codon=='UUU' or codon=='UUC':
			protein+="F"
		if codon=='UUA' or codon=='UUG' or codon=='CUU' or codon=='CUC' or codon=='CUA' or codon=='CUG':
			protein+="L"
		if codon=='AUU' or codon=='AUC' or codon=='AUA':
			protein+="I"
		if codon == 'AUG':
			protein+="M"
		if codon=='GUU' or codon=='GUC' or codon=='GUA' or codon=='GUG':
			protein+="V"
		if codon=='UCU' or codon=='UCC' or codon=='UCA' or codon=='UCG':
			protein+="S"
		if codon=='CCU' or codon=='CCC'or codon=='CCA' or codon=='CCG':
			protein+="P"
		if codon=='ACU' or codon=='ACC' or codon=='ACA' or codon=='ACG':
			protein+="T"
		if codon=='GCU' or codon=='GCC' or codon=='GCA' or codon=='GCG':
			protein+="A"
		if codon=='UAU' or codon=='UAC':
			protein+="T"
		if codon=='CAU' or codon=='CAC':
			protein+="H"
		if codon=='CAA' or codon=='CAG':
			protein+="E"
		if codon=='AAU' or codon=='AAC':
			protein+="N"
		if codon=='AAA' or codon=='AAG':
			protein+="K"
		if codon=='GAU' or codon=='GAC':
			protein+="D"
		if codon=='GAA' or codon=='GAG':
			protein+="E"
		if codon=='UGU' or codon=='UGC':
			protein+="C"
		if codon=='UGG':
			protein+="W"
		if codon=='CGU' or codon=='CGC' or codon=='CGA' or codon=='CGG':
			protein+="N"
		if codon=='AGU' or codon=='AGC':
			protein+="S"
		if codon=='AGA' or codon=='AGG':
			protein+="R"
		if codon=='GGU' or codon=='GGC' or codon=='GGA' or codon=='GGG':
			protein+="G"
		if codon=='UAA' or codon=='UAG' or codon=='UGA':
			break
	print("THE PROTEIN SEQUENCE OF THE MRNA::",protein)
else:
	print("NO START CODON FOUND")
