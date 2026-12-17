"""Oddiy kalkulyator moduli (12-amaliy mashg'ulot, 12-topshiriq)."""
 
 
def qosh(a, b):
    """Ikki son yig'indisini qaytaradi."""
    return a + b
 
 
def ayir(a, b):
    """Ikki son ayirmasini qaytaradi."""
    return a - b
 
 
if __name__ == "__main__":
    print("Yig'indi:", qosh(12, 8))
    print("Ayirma:", ayir(12, 8))

# 3.2. VS Code Merge Editor’da Accept Both orqali hal qilingan yakuniy kod
# Merge Editor oynasida Accept Both tanlanib, barcha konflikt belgilari olib tashlangandan so‘ng kalkulyator.py fayli quyidagi toza ko‘rinishga keldi:
# """Oddiy kalkulyator moduli (12-amaliy mashg'ulot, 12-topshiriq)."""
 
 
def qosh(a, b):
    """Ikki son yig'indisini qaytaradi."""
    return a + b
 
 
def ayir(a, b):
    """Ikki son ayirmasini qaytaradi."""
    return a - b
 
 
if __name__ == "__main__":
    print("Yig'indi:", qosh(12, 8))
    print("Ayirma:", ayir(12, 8))
    print(f"12 + 8 = {qosh(12, 8)}")
    print(f"12 - 8 = {ayir(12, 8)}")
