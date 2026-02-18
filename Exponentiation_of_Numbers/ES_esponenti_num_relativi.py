"""
Letti due numeri interi positivi o negativi a e b da input realizzare un programma Python che contenga due funzioni:
     1) la prima calcola e restituisce la potenza a elevato a b usando la funzione pow  del modulo math
     2) la seconda calcola e restituisce la potenza a elevato a b usando moltiplicazioni successive

Le due funzioni devono essere richiamate nel main che si occuperà di stampare i risultati ottenuti con le due funzioni
"""
import time

#---FUNCTION TO CHECK IF THE INPUT IS AN INTEGER---
def get_integer(num)->int:
    
    while True:
        try:
            num = int(num)
        except ValueError:
            print("Il numero inserito non è valido. Riprovare.\n")
            num = input("Inserici nuovamente un numero intero: ")
        else:
            break
        
    return num



#---FIRST INPUT NUMBER RAISED TO THE POWER OF THE SECOND INPUT NUMBER WITH THE
#---POW FUNCTION, FROM THE MATH MODULE
def automatic_power(number_1:int, number_2:int):
    power_num= pow(number_1,number_2)

    return power_num



#---FIRST INPUT NUMBER RAISED TO THE POWER OF THE SECOND INPUT NUMBER WITH THE
#---METHOD OF THE SUBSEQUENT MULTIPLICATIONS. (AKA MANUAL METHOD FOR POW) 
def manual_power(number_1:int, number_2:int):
     
     
     match (number_1, number_2):
          case (_,_) if all((number_1!=0, number_2>0)): # if a!=0 and b>0: pow(a,b) #in this case is manual, no pow()
               power_num=number_1
               for i in range(1, number_2):
                    power_num*=number_1

          case (_,_) if all((number_1>=0, number_2==0)): # if (a==n or a==0) and b==0: result=1
             power_num=1

          case (_,_) if all((number_1==0, number_2>=0)): # if a==0 and (b==n or b==0): result=0
             power_num=0
          
          case (_,_) if all((number_1>0, number_2<0)): # if a>0 and b<0: #si fa la potenza e poi il reciproco di b
             power_num=number_1
             positive_number_2=number_2-number_2-number_2 #this way the number becomes positive    
              
             for i in range(1, positive_number_2):
                    power_num*=number_1
                    
             power_num= 1/power_num
          
          case (_,_) if all((number_1<0, number_2<0)): #if a<0 and b<0: #---
              power_num=number_1                       #---se b è dispari: il risultato è negativo
                                                       #---se b è pari: il risultato è positivo

              positive_number_2=number_2-number_2-number_2 #this way the number becomes positive    
              
              for i in range(1, positive_number_2):
                    power_num*=number_1
                    
              power_num= 1/power_num
             
             
          case (_,_): #default case if everything else fails
             power_num= None
             print("No possible solution")
           
     
     return power_num

        

#---MAIN FUNCION---    
def main():
     print('''
           Questo programma prendera in input due numeri e stamperà
           il risultato del primo numero elevato al secondo.
           ''')
     print("")

     time.sleep(2) #time delay because, yes. It looks better this way


     num_1 = input("Inserisci un numero intero: ")
     num_1 = get_integer(num_1)

     num_2 = input("Inserisci un secondo numero intero: ")
     num_2 = get_integer(num_2) 

     print(f"Il primo numero elevato al secondo(con la funzione pow) equivale a: {automatic_power(num_1, num_2)}\n")

     print(f"Il primo numero elevato al secondo(con le moltiplicazioni successive) equivale a: {manual_power(num_1, num_2)}\n")

     manual_power(num_1, num_2)

#--MAIN FUNCTION EXECUTION--
if __name__ == "__main__":
    main()