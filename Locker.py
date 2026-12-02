# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 14:08:37 2026

@author: User
"""

class Locker :
    def __init__(self, name, pin):
        self.__name = name
        self.__pin = pin
        self.__closed = True 
        self.__wrong = 0
    def get_wrong(self):
        return self.__wrong
    def is_closed(self):
        if  self.__closed :
            return True 
        return False
    def __stuck(self):
        if self.__wrong >= 3:
            return True 
        return False
    def is_stuck(self):
        if self.__stuck():
            return True
        return False
    def close(self):
        if self.is_stuck() :
            print('Locker stuck')
        elif self.is_closed():
            print('Already closed')
        else :
            self.__closed = True
            print('Closed')
    def set_pin(self, pin):
        if self.is_closed():
            print('Cannot change pin.')
        else:
            self.__pin = pin
            print('Pin changed.')
   
    def __str__(self):
        
        s = ''
        if self.is_stuck():
            s = 'stuck'
        elif  self.is_closed():
            s = 'closed.'
        else:
            s = 'open'
        
        return f'Locker {self.__name}: {s}'
    def open(self,pin):
        if self.is_stuck():
            print('Locker stuck.')
        elif not self.is_stuck() and not self.is_closed() :
            print('Already open.')
        elif pin != self.__pin:
            self.__wrong += 1 
            print('Wrong pin.')
            if self.is_stuck():
                print('Locker stuck.')
        else :
            self.__closed = False
            self.__wrong = 0 
            print('Open.')



