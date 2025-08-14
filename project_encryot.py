import tkinter as tk
import unicodedata


def open_first_window():
    second_window1 = tk.Toplevel(root)
    second_window1.title("MALEK ALZAEEM-1")
    second_window1.geometry("700x470+400+200")
    second_window1.configure(bg='beige')
    label = tk.Label(second_window1, text="CRYPTOGRAPHY")
    label.pack(pady=20)
    eng_cap = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    eng_sml = "abcdefghijklmnopqrstuvwxyz"
    def encrpt(Text, key):
                result = ""
                for i in Text:
                    if i.isalpha():
                        poo = unicodedata.name(i).split()
                        if poo[1] == "CAPITAL":
                            result += eng_cap[(eng_cap.index(i) + key) % len(eng_cap)]
                        elif poo[1] == "SMALL":
                            result += eng_sml[(eng_sml.index(i) + key) % len(eng_sml)]
                        else:
                            print("error")                
                    else:
                        result += i
                text2=result

                
                text3= result

                alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
                reversed_alphabet = alphabet[::-1] 
                result = ""

                for char in text2: 
                    if char.upper() in alphabet:
                        index = alphabet.index(char.upper())
                        if char.isupper():
                            result += reversed_alphabet[index]  
                        else:
                            result += reversed_alphabet[index].lower()  
                    else:
                        result += char  
                
                text3=result
            
                result=''
                count=0
                pre_index=0

                for i in text3:
                    if i.isalpha():
                        if count==0:
                            pv=ord(i)-97   
                            result+=chr((pv+key) %26+97) 
                            count+=1   
                            pre_index=pv  

                        else:
                            pv=ord(i)-97
                            result+=chr((pv+pre_index)%26+97)
                            pre_index=pv 
                    else:
                        result+=i 
                return result



            

    def decrypt(text,key):
                result1=""
                count = 0
                pre_index = 0

                for i in text:
                    if i.isalpha():
                        if count == 0:
                            cv = ord(i) - 97
                            result1 += chr((cv - key + 26) % 26 + 97)
                            count += 1
                            pre_index = ord(result1[-1]) - 97
                        else:
                            cv = ord(i) - 97
                            result1 += chr((cv - pre_index + 26) % 26 + 97)
                            pre_index = ord(result1[-1]) - 97
                    else:
                        result1 += i
                text2=result1
                result2=""
                alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
                reversed_alphabet = alphabet[::-1] 

                for char in text2: 
                    if char.upper() in alphabet:
                        index = alphabet.index(char.upper())
                        if char.isupper():
                            result2 += reversed_alphabet[index]  
                        else:
                            result2 += reversed_alphabet[index].lower()  
                    else:
                        result2 += char  

                tteext= result2
                result3=""
                for i in tteext:
                    if i.isalpha():
                        poo = unicodedata.name(i).split()
                        if poo[1] == "CAPITAL":
                            result3 += eng_cap[(eng_cap.index(i) - key) % len(eng_cap)]
                        elif poo[1] == "SMALL":
                            result3 += eng_sml[(eng_sml.index(i) - key) % len(eng_sml)]
                        else:
                            print("errer")                
                    else:
                        result3 += i
                return result3



    def encrypt_text():
        plaintext = entry_text.get("1.0", tk.END).strip()
        shift = int(entry_shift.get())
        encrypted = encrpt(plaintext, shift)
        encrypted_label.config(text=f"Ciphar-Text: {encrypted}")

    def decrypt_text():
        ciphertext = entry_text.get("1.0", tk.END).strip()
        shift = int(entry_shift.get())
        decrypted = decrypt(ciphertext, shift)
        decrypted_label.config(text=f"Plain-Text: {decrypted}")

        
      

    label_text = tk.Label(second_window1, text="Enter the text:")
    label_text.pack()

    entry_text = tk.Text(second_window1, height=7, width=50 ,bg='light yellow')
    entry_text.pack()

    label_shift = tk.Label(second_window1, text="Enter the key:")
    label_shift.pack()

    entry_shift = tk.Entry(second_window1,bg='light yellow')
    entry_shift.pack()

    button_frame1 = tk.Frame(second_window1)
    button_frame1.pack(pady=20)  

    encrypt_button = tk.Button(button_frame1 ,bg='orange', text="ENCRYPTION", command=encrypt_text)
    encrypt_button.pack(side=tk.LEFT,padx=5)

    decrypt_button = tk.Button(button_frame1 ,bg='orange', text="DECRYPTION", command=decrypt_text)
    decrypt_button.pack(side=tk.LEFT,padx=5)

    encrypted_label = tk.Label(second_window1, text="Ciphar-Text:")
    encrypted_label.pack()

    decrypted_label = tk.Label(second_window1, text="Plain-Text:")
    decrypted_label.pack()

    back_button2 = tk.Button(second_window1 ,bg='orange'  , width=10, text="Back",command=second_window1.destroy)
    back_button2.pack(pady=10)





def open_second_window():
    second_window2 = tk.Toplevel(root)
    second_window2.title("MALEK ALZAEEM-2")
    second_window2.geometry("700x470+400+200")
    second_window2.configure(bg='beige')

    label = tk.Label(second_window2, text="CRYPTOGRAPHY")
    label.pack(pady=20)
    eng_cap = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    eng_sml = "abcdefghijklmnopqrstuvwxyz"
    arbic = "ؠءآأؤإئابةتثجحخدذرزسشصضطظعغػؼؽؾؿفقكلمنهوىيًٌٍَُِّْٕٖٜٟٓٔٗ٘ٙٚٛٝٞ"

    def enc_casaer(Plint_Text, key):
        result = ""
        for i in Plint_Text:
            if i.isalpha():
                poo = unicodedata.name(i).split()
                if poo[1] == "CAPITAL":
                    result += eng_cap[(eng_cap.index(i) + key) % len(eng_cap)]
                elif poo[1] == "SMALL":
                    result += eng_sml[(eng_sml.index(i) + key) % len(eng_sml)]
                elif poo[0] == "ARABIC":
                    result += arbic[(arbic.index(i) + key) % len(arbic)]
            else:
                result += i
        return result        
    def dec_casaer(cipher_text, key):
        result = ""
        for i in cipher_text:
            if i.isalpha():
                poo = unicodedata.name(i).split()
                if poo[1] == "CAPITAL":
                    result += eng_cap[(eng_cap.index(i) - key) % len(eng_cap)]
                elif poo[1] == "SMALL":
                    result += eng_sml[(eng_sml.index(i) - key) % len(eng_sml)]
                elif poo[0] == "ARABIC": 
                    result += arbic[(arbic.index(i) - key) % len(arbic)]
            else:
                result += i
        return result         

    def encrypt_text1():
        plain_Text = entry_text.get("1.0", tk.END).strip()
        shift = int(entry_shift.get())
        encrypted = enc_casaer(plain_Text, shift)
        encrypted_label.config(text=f"Ciphar-Text: {encrypted}")

    def decrypt_text1():
        ciphertext = entry_text.get("1.0", tk.END).strip()
        shift = int(entry_shift.get())
        decrypted = dec_casaer(ciphertext, shift)
        decrypted_label.config(text=f"Plain-Text: {decrypted}")


    label_text = tk.Label(second_window2, text="Enter the text:")
    label_text.pack()

    entry_text = tk.Text(second_window2, height=7, width=50 ,bg='light yellow')
    entry_text.pack()

    label_shift = tk.Label(second_window2, text="Enter the key:")
    label_shift.pack()

    entry_shift = tk.Entry(second_window2 ,bg='light yellow')
    entry_shift.pack()

    button_frame1 = tk.Frame(second_window2)
    button_frame1.pack(pady=20) 

    encrypt_button = tk.Button(button_frame1 ,bg='orange', text="ENCRYPTION", command=encrypt_text1)
    encrypt_button.pack(side=tk.LEFT,padx=5)

    decrypt_button = tk.Button(button_frame1 ,bg='orange', text="DECRYPTION", command=decrypt_text1)
    decrypt_button.pack(side=tk.LEFT,padx=5)

    encrypted_label = tk.Label(second_window2, text="Plain-Text:")
    encrypted_label.pack()

    decrypted_label = tk.Label(second_window2, text="Ciphar-Text:")
    decrypted_label.pack()
    
    close_button = tk.Button(second_window2 ,bg='orange'  , width=10, text="Back", command=second_window2.destroy)
    close_button.pack(pady=10)





def open_third_window():
    second_window3 = tk.Toplevel(root)
    second_window3.title("MALEK ALZAEEM-3")
    second_window3.geometry("700x470+400+200")
    second_window3.configure(bg='beige')

    label = tk.Label(second_window3, text="CRYPTOGRAPHY")
    label.pack(pady=20)

    def enc_poly(text,key):
        result=""
        cont=0
        pre=0
        for i in text:
            if i.isalpha():
                if cont == 0:
                    pv=ord(i)-97
                    result+=chr((pv+key)%26 + 97)
                    cont+=1
                    pre=pv
                else:
                    pv=ord(i)-97
                    result+=chr((pv+pre)%26+97)
                    pre=pv
            else:
                result+=i
        return result


    def dec_poly(ciphertext, key):
        result = ''
        count = 0
        pre_index = 0

        for i in ciphertext:
            if i.isalpha():
                if count == 0:
                    cv = ord(i) - 97
                    result += chr((cv - key + 26) % 26 + 97)
                    count += 1
                    pre_index = ord(result[-1]) - 97
                else:
                    cv = ord(i) - 97
                    result += chr((cv - pre_index + 26) % 26 + 97)
                    pre_index = ord(result[-1]) - 97
            else:
                result += i
            
        return result


    def encrypt_text2():
        plaintext = entry_text.get("1.0", tk.END).strip()
        shift = int(entry_shift.get())
        encrypted = enc_poly(plaintext, shift)
        encrypted_label.config(text=f"Ciphar-Text: {encrypted}")

    def decrypt_text2():
        ciphertext = entry_text.get("1.0", tk.END).strip()
        shift = int(entry_shift.get())
        decrypted = dec_poly(ciphertext, shift)
        decrypted_label.config(text=f"Plain-Text: {decrypted}")

    label_text = tk.Label(second_window3, text="Enter the text:")
    label_text.pack()

    entry_text = tk.Text(second_window3, height=7, width=50 ,bg='light yellow')
    entry_text.pack()

    label_shift = tk.Label(second_window3, text="Enter the key:")
    label_shift.pack()

    entry_shift = tk.Entry(second_window3 ,bg='light yellow')
    entry_shift.pack()

    button_frame1 = tk.Frame(second_window3)
    button_frame1.pack(pady=20) 

    encrypt_button = tk.Button(button_frame1 ,bg='orange', text="ENCRYPTION", command=encrypt_text2)
    encrypt_button.pack(side=tk.LEFT,padx=5)

    decrypt_button = tk.Button(button_frame1 ,bg='orange', text="DECRYPTION", command=decrypt_text2)
    decrypt_button.pack(side=tk.LEFT,padx=5)

    encrypted_label = tk.Label(second_window3, text="Plain-Text:")
    encrypted_label.pack()

    decrypted_label = tk.Label(second_window3, text="Ciphar-Text:")
    decrypted_label.pack()

    close_button = tk.Button(second_window3 ,bg='orange'  , width=10, text="Back", command=second_window3.destroy)
    close_button.pack(pady=10)




def open_fourth_window():
    second_window4 = tk.Toplevel(root)
    second_window4.title("MALEK ALZAEEM-4")
    second_window4.geometry("700x470+400+200")
    second_window4.configure(bg='beige')

    label = tk.Label(second_window4, text="CRYPTOGRAPHY")
    label.pack(pady=20)

    def enc_alphabet(text5):
        alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        reversed_alphabet = alphabet[::-1] 
        result = ""

        for char in text5: 
            if char.upper() in alphabet:
                index = alphabet.index(char.upper())
                if char.isupper():
                    result += reversed_alphabet[index]  
                else:
                    result += reversed_alphabet[index].lower()  
            else:
                result += char  
                
        return result


    def encrypt_text3():
        plaintext = entry_text.get("1.0", tk.END).strip()
        encrypted = enc_alphabet(plaintext)
        encrypted_label.config(text=f"text : {encrypted}")


    label_text = tk.Label(second_window4, text="Enter the text:")
    label_text.pack()

    entry_text = tk.Text(second_window4, height=7, width=50 ,bg='light yellow')
    entry_text.pack()

    encrypt_button = tk.Button(second_window4 ,bg='orange', text="ENCRYP-DECRYPT", command=encrypt_text3)
    encrypt_button.pack()


    encrypted_label = tk.Label(second_window4, text="Plain-Text:")
    encrypted_label.pack()

    close_button = tk.Button(second_window4 ,bg='orange'  , width=10, text="Back", command=second_window4.destroy)
    close_button.pack(pady=10)





def open_fifth_window():
    second_window5 = tk.Toplevel(root)
    second_window5.title("MALEK ALZAEEM-5")
    second_window5.geometry("700x470+400+200")
    second_window5.configure(bg='beige')

    label = tk.Label(second_window5, text="CRYPTOGRAPHY")
    label.pack(pady=20)


    def enc_ve(text,key):
        result=""
        if len(text)<len(key):
            for i in range(len(text)):
                if text[i].isalpha():
                    num1=ord(text[i])-97
                    num2=ord(key[i])-97
                    num3=(num1+num2)%26+97
                    result+=chr(num3)
                else:
                    result+=text[i]
            return result
        else:    
            for j in range(len(text)) :
                if text[j].isalpha():
                    num1=ord(text[j])-97
                    num2=ord(key[j])-97
                    num3=(num1+num2)%26+97
                    result+=chr(num3)
                else:
                    result+=text[j]
        return result

    def dec_ve(text,key):
        result=""
        if len(text)<len(key):
            for i in range(len(text)):
                if text[i].isalpha():
                    num1=ord(text[i])-97
                    num2=ord(key[i])-97
                    num3=(num1-num2)%26+97
                    result+=chr(num3)
                else:
                    result+=text[i]
            return result

        else:
            for i in range(len(text)-len(key)) :
                key+=key[i]
                for j in range(len(text)) :
                    if text[j].isalpha():
                        num1=ord(text[j])-97
                        num2=ord(key[j])-97
                        num3=(num1-num2)%26+97
                        result+=chr(num3)
                    else:
                        result+=text[j]
        return result




    def encrypt_text4():
        pl_Text = entry_text.get("1.0", tk.END).strip()
        shift = entry_shift.get()
        encrypted = enc_ve(pl_Text, shift)
        encrypted_label.config(text=f"Ciphar-Text: {encrypted}")

    def decrypt_text4():
        cipher_text = entry_text.get("1.0", tk.END).strip()
        shift = entry_shift.get()
        decrypted = dec_ve(cipher_text, shift)
        decrypted_label.config(text=f"Plain-Text: {decrypted}")


    label_text = tk.Label(second_window5, text="Enter the text:")
    label_text.pack()

    entry_text = tk.Text(second_window5, height=7, width=50 ,bg='light yellow')
    entry_text.pack()

    label_shift = tk.Label(second_window5, text="Enter the key:")
    label_shift.pack()

    entry_shift = tk.Entry(second_window5 ,bg='light yellow')
    entry_shift.pack()

    button_frame1 = tk.Frame(second_window5)
    button_frame1.pack(pady=20) 

    encrypt_button = tk.Button(button_frame1 ,bg='orange', text="ENCRYPTION", command=encrypt_text4)
    encrypt_button.pack(side=tk.LEFT,padx=5)

    decrypt_button = tk.Button(button_frame1 ,bg='orange', text="DECRYPTION", command=decrypt_text4)
    decrypt_button.pack(side=tk.LEFT,padx=5)

    encrypted_label = tk.Label(second_window5, text="Plain-Text:")
    encrypted_label.pack()

    decrypted_label = tk.Label(second_window5, text="Ciphar-Text:")
    decrypted_label.pack()

    close_button = tk.Button(second_window5 ,bg='orange'  , width=10, text="Back", command=second_window5.destroy)
    close_button.pack(pady=10)





def open_sixth_window():
    second_window6 = tk.Toplevel(root)
    second_window6.title("MALEK ALZAEEM-6")
    second_window6.geometry("700x470+400+200")
    second_window6.configure(bg='beige')

    label = tk.Label(second_window6, text="CRYPTOGRAPHY")
    label.pack(pady=20)

    def enc_mixde(text,key):
        key_list=""
        key=key.lower()
        for char in key:
            if char not in key_list and "a" <= char <= "z":
                key_list+=char

        for i in range(ord("a"),ord("z")+1):
            if chr(i) not in key_list:
                key_list+=chr(i)
        ctext=""
        for i in text:
            if "a" <= i.lower() <= "z":
                if i.isupper():
                    val=ord(i)-65 #2
                    ctext+=key_list[val].upper()
                else:
                    val=ord(i)-97 #2
                    ctext+=key_list[val]
            else:
                ctext+=i
        return ctext
        


    def dec_mixde(text,key):
        key_list=""
        key=key.lower()
        for char in key:
            if char not in key_list and "a" <= char <= "z":
                key_list+=char

        for i in range(ord("a"),ord("z")+1):
            if chr(i) not in key_list:
                key_list+=chr(i)
        ctext=""
        for i in text:
            if "a" <= i.lower() <= "z":
                if i.isupper():
                    val=key_list.index(i.lower())+65
                    ctext+=chr(val)
                else:
                    val=key_list.index(i)+97
                    ctext+=chr(val)
            else:
                ctext+=i
        return ctext

    def encrypt_text5():
        pl_Text = entry_text.get("1.0", tk.END).strip()
        shift = entry_shift.get()
        encrypted = enc_mixde(pl_Text, shift)
        encrypted_label.config(text=f"Ciphar-Text: {encrypted}")

    def decrypt_text5():
        cipher_text = entry_text.get("1.0", tk.END).strip()
        shift = entry_shift.get()
        decrypted = dec_mixde(cipher_text, shift)
        decrypted_label.config(text=f"Plain-Text: {decrypted}")


    label_text = tk.Label(second_window6, text="Enter the text:")
    label_text.pack()

    entry_text = tk.Text(second_window6, height=7, width=50 ,bg='light yellow')
    entry_text.pack()

    label_shift = tk.Label(second_window6, text="Enter the key:")
    label_shift.pack()

    entry_shift = tk.Entry(second_window6 ,bg='light yellow')
    entry_shift.pack()

    button_frame1 = tk.Frame(second_window6)
    button_frame1.pack(pady=20) 

    encrypt_button = tk.Button(button_frame1 ,bg='orange', text="ENCRYPTION", command=encrypt_text5)
    encrypt_button.pack(side=tk.LEFT,padx=5)

    decrypt_button = tk.Button(button_frame1 ,bg='orange', text="DECRYPTION", command=decrypt_text5)
    decrypt_button.pack(side=tk.LEFT,padx=5)

    encrypted_label = tk.Label(second_window6, text="Plain-Text:")
    encrypted_label.pack()

    decrypted_label = tk.Label(second_window6, text="Ciphar-Text:")
    decrypted_label.pack()

    close_button = tk.Button(second_window6 ,bg='orange'  , width=10 , text="Back", command=second_window6.destroy)
    close_button.pack(pady=10)







def exit_program():
    root.destroy()   



root = tk.Tk()
root.title("CRYPTOGRAPHY")
root.geometry("700x470+400+200")
root.configure(bg='beige')

label = tk.Label(root, text="Welcome!")
label.pack(pady=20)

button_frame1 = tk.Frame(root)
button_frame1.pack(pady=20)

button_frame2 = tk.Frame(root)
button_frame2.pack(pady=20)

button_frame3 = tk.Frame(root)
button_frame3.pack(pady=20)

open_button = tk.Button(button_frame1, text="All" ,bg='orange' , height=3, width=15, command=open_first_window)
open_button.pack(side=tk.LEFT,padx=5)

open_button2 = tk.Button(button_frame1, text="Caesar" ,bg='orange' , height=3, width=15,command=open_second_window )
open_button2.pack(side=tk.LEFT,padx=5)

open_button = tk.Button(button_frame2, text="Polyalphaptk" ,bg='orange' , height=3, width=15,  command=open_third_window)
open_button.pack(side=tk.LEFT,padx=5)

open_button2 = tk.Button(button_frame2, text="Alphabet" ,bg='orange' , height=3, width=15, command=open_fourth_window)
open_button2.pack(side=tk.LEFT,padx=5)

open_button2 = tk.Button(button_frame3, text="Veganer" ,bg='orange' , height=3, width=15,  command=open_fifth_window)
open_button2.pack(side=tk.LEFT,padx=5)


open_button2 = tk.Button(button_frame3, text="Mixde" ,bg='orange' , height=3, width=15, command=open_sixth_window )
open_button2.pack(side=tk.LEFT,padx=5)


exit_button = tk.Button(root, text="EXIT" ,bg='orange' , height=2, width=34, command=exit_program)
exit_button.pack(pady=10)

label_text = tk.Label(root, text="Developed by MALEK ALZAEEM")
label_text.pack()

root.mainloop()