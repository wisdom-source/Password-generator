# ...existing code...
import random
import pyperclip
def gerar_senha():
    s = input("Deseja gerar uma senha? (s/n): ")
    if s.lower() != 's':
        print("Operação cancelada.")
        return
    letras = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
    senha1 = random.randint(10, 99)
    senha2 = random.randint(10, 99)
    senha3 = random.randint(10, 99)
    senha4 = random.sample(letras, k=4)
    senha_final = f"{senha1}-{senha2}-{senha3}-" + ''.join(senha4)
    print("Senha gerada:", senha_final)
    q = input("Você quer caracteres especiais na sua senha? (s/n): ")
    if q.lower() == 's':
        especiais = '!@#$%&*'
        senha_final += random.choice(especiais)
        c = input("Deseja copiar a senha para a área de transferência? (s/n): ")
        print (senha_final)
        if c == 's':
            pyperclip.copy(senha_final)
            print("Senha copiada para a área de transferência.")
    
gerar_senha()
