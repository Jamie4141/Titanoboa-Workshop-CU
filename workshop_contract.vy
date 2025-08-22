# pragma version 0.4.3
'''
@license MIT
@author Jamie
@title Titanoboa Workshop Contract
'''
OWNER: public(immutable(address))

my_bool: public(bool)


@deploy
def __init__():
    OWNER = msg.sender

@external
def set_bool(val: bool):
    self.my_bool = val


@external
@view
def get_bool() -> bool:
    return self.my_bool
    

    



