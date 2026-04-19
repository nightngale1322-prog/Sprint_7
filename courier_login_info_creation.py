import random as r
class LoginInfoCreation:
    def login_create():
        login = f"{r.choice(['petya', 'sasha', 'michail', 'pavel', 'maxim', 'andre'])}, {r.randint(10000, 99999)}"
        return login
    
    def password_create():
        password = str(r.randint(10000000,99999999))
        return password