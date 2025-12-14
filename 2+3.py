# Simulasi memori dan register
memori = {}
ACC = 0

# Definisi instruksi
def LOAD(alamat):
    global ACC
    ACC = memori[alamat]

def ADD(alamat):
    global ACC
    ACC += memori[alamat]

def STORE(alamat):
    memori[alamat] = ACC

def HALT():
    print("Program berhenti")

# Inisialisasi memori
memori[14] = 2
memori[15] = 3


# Program (urutan instruksi)
LOAD(14)      
ADD(15)       
STORE(13)     
HALT()

# Cek hasil
print("Isi memori 13:", memori[13])
