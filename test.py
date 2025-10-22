
def hesapmakinesi(ilksayi,islem,ikincisayi): 
    if islem == '+' :
        return ilksayi+ikincisayi
    elif islem == '-' :
        return ilksayi-ikincisayi   
    elif islem == '*' :
        return ilksayi*ikincisayi 
    elif islem == '/' :
        if ikincisayi !=0 :
            return ilksayi/ikincisayi 
        else :
            return 'sifira bölme hatasi'
    elif islem == '**' :
        return ilksayi ** ikincisayi
    else :
        return 'hatali islem!'

print(hesapmakinesi(31,'*',62))


