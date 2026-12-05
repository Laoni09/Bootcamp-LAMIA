lockdown = True
grana = 30

# if else numa linha só
status = 'Em casa' if lockdown and grana <= 100 else 'Uhu'

print(f'Status é: {status}')