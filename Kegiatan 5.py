import getpass

uid = input('Masukkan user id anda: ')
pwd = getpass.getpass('Masukkan password anda: ')

print('\n===Data Login anda===')
print('username:', uid)
print('password:', pwd)