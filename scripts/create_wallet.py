"""
MakerKit Wallet Creation Script
Creates a Bittensor wallet for the MakerKit subnet.
"""
import bittensor as bt

def create_wallet(name='makerkit', hotkey='default'):
    wallet = bt.Wallet(name=name, hotkey=hotkey)
    wallet.create(coldkey_use_password=False, hotkey_use_password=False)
    print(f'Wallet: {wallet.name}')
    print(f'Coldkey: {wallet.coldkeypub.ss58_address}')
    print(f'Hotkey: {wallet.hotkey.ss58_address}')
    print('Wallet created successfully!')
    return wallet

if __name__ == '__main__':
    create_wallet()
