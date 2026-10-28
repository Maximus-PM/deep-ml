def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
	# Return a list where each element is the dot product of a row of 'a' with 'b'.
	# If the number of columns in 'a' does not match the length of 'b', return -1.
	l=[]
	if len(a[0])==len(b):
		for j in range(len(a)):
			s=0
			for i in range(len(b)):
				s+=b[i]*a[j][i]
			l.append(s)
	else:
		return -1
	return l