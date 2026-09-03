"""
file :- DeprecationWarning.py
Program Title : Deprecation Warning 
Aim : get Warning 
Author: Shubham Khedkar
Date: 2026-09-03
"""

from database import databases
class user :
    def _init_(self , username , password):
        self.username = username
        self.password = password
    def register(self) :
        database.write(self.username , self.password)
        raise DeprecationWarning('user #register still works , but is deprecated')
    @classmethod
    def register_user(cls , username , password):
        database.write(username , password)
        return cls(username , password)