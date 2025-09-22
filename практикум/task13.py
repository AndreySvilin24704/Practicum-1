ticket_ct=0  
while True:
    ticket=input()
    ticket_ct+=1
    if len(ticket)%2==0:
        half=len(ticket)//2
        first_half=ticket[:half]
        second_half=ticket[half:]
        sum_fst=0
        sum_sec=0
        for digit in first_half:
            sum_fst+=int(digit)
        for digit in second_half:
            sum_sec+=int(digit)
        if sum_fst==sum_sec:
            print("Порядковый номер"+str(ticket_ct))
            break