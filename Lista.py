def head(lista):
    return lista[0]

def tail(lista):
    return lista[1:]

def init(lista):
    return lista[:-1]

def last(lista):
    return lista[-1]

def Fibonacci(n):
    if (n==0):
        return 0
    elif (n==1):
        return 1
    else:
        return Fibonacci(n-1)+ Fibonacci(n-2)

def Fatorial(n):
    if (n==1):
        return 1
    if (n==0):
        return 1
    return n*Fatorial(n-1)

def E8(n):
    if (n==0):
        return 1
    return (1/Fatorial(n)) + E8(n-1)

def SomaNegativos(lista):
    soma=0
    if (head(lista)<0):
        soma=head(lista)
    if (head(lista)==0):
        return 0
    return soma +SomaNegativos(tail(lista))

def SomNeg(n):
    neg = 0
    if (n==0):
        return 0
    elif (n<0):
        neg = n
    
    return neg + SomNeg(int(input()))

def QuantNegativos(n):
    if (n==0):
        return 0
    else: 
        num=float(input())
        TemNeg=0
        if (num<0):
            TemNeg=1

        return (TemNeg + QuantNegativos(n-1))
        
def lenLista10(lista):
    if (lista == []):
        return 0
    return 1 + lenLista10(tail(lista))

def EhPrimo(n):
    if ((n==1) or (n==0)):
        return 0
    else: 
        return auxEhPrimo(n, n-1)

def auxEhPrimo(n, i):
    if ((i==1) or (i==0)):
        return 1
    elif (n%i==0):
        return 0
    
    return auxEhPrimo(n, i-1)

# QUESTÃO 12 #######################
def NPrimeirosPrimos(n):
    return auxPrimPrimos(n, 2)

def auxPrimPrimos(n, i):
    if (n>0):
        if (EhPrimo(i)):
            print(i)
            return auxPrimPrimos(n-1,i+1)
        else:
            return auxPrimPrimos(n,i+1)

# QUESTÃO 13 #######################
def Concat(l1, l2):
    if (l1==[]):
        return l2
    if (l2 != []):
        l1=l1+[head(l2)]
        return Concat(l1, tail(l2))
    else:
        return l1
    
# QUESTÃO 14 #######################
def TaNaLista(l, n):
    if (l == []):
        return 0
    else:
        if (head(l)==n):
            return 1
        else:
            return TaNaLista(tail(l), n)

# QUESTÃO 15 #######################
def ListUnion(l1,l2):
    if (l2 != []):
        if (not TaNaLista(l1, head(l2))):
            l1=l1+[head(l2)]
            print(l1)
        return ListUnion(l1, tail(l2))
    else:
        return l1

# QUESTÃO 16 #######################
def qtdMaioresqueN(list, n):
    if (list ==[]):
        return 0
    if (head(list)>n):
        return 1 + qtdMaioresqueN(tail(list), n)
    else:
        return qtdMaioresqueN(tail(list), n)

# QUESTÃO 17 #######################

def MaioresqueN (ListaOriginal, n):
    if (ListaOriginal==[]):
        return []
    if (head(ListaOriginal)>n):
        return Concat(MaioresqueN(tail(ListaOriginal), n),[head(ListaOriginal)])
    else:
        return MaioresqueN(tail(ListaOriginal), n)

# QUESTÃO 18 #######################

def InverteLista(list):
    if (list==[]):
        return []
    else:
        return Concat(InverteLista(tail(list)), [head(list)])
    
# QUESTÃO 19 #######################

def Palindromo(w):
    if (w):
        return w+f"{auxPalindromo(w)}"
    else:
        return ""
    
def auxPalindromo(w):
    if (w):
        print(w[1:])
        return f"{w[-1]}{auxPalindromo(w[:-1])}"
    else:
        return ""

# QUESTÃO 20 #######################

def RetiraDaLista(l1, l2):
    if (l1 == [] or l2 == []):
        return []
    if (TaNaLista(l1, head(l2))):
        return RetiraDaLista(l1, tail(l2))
    else:
        return Concat([head(l2)],RetiraDaLista(l1, tail(l2)))

# QUESTÃO 21 #######################

def consoantList(l1,l2):
    if (l1 == "" or l2==""):
        return True
    if head(l2) not in "aeiou":
        if (head(l2)== head(l1)):
            return consoantList(tail(l1), tail(l2))
        else:



l = [0,6,4,1,7 ,10]
l2 = [2,-4,4,7,11,17,0,5,3]

w = "sofia"
print(RetiraDaLista(l,l2))