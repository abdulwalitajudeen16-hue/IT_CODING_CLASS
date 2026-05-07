# ATM TRANSACTION

balance = 50000
pin = input('Enter a pin: ')

# create a variable that take in boolean value and return if they want to perform another transaction


if pin == '11110':
    while True:
        transaction = input(' What do you want to do today? '
                            'Enter 1 for withdraw, '
                            '2 for Balance Check, '
                            '3 for transfer  '
                            '4 for deposit '
                            'q to quit: Press the q to quit: ', )
        if transaction.lower() == 'q':
            break
        elif transaction == '1':
            amount = float(input('Enter the amount you want to withdraw: '))
            if amount <= balance:
                print(f'Take your cash of {amount}')
                print(f'Your cash is {balance - amount}')

            else:
                print(f'Above your current amount in bank which is {balance}')
                continue

        elif transaction == '2':
            print(f'Your Balance is {balance}')


        elif transaction == '3':
            transfer = float(input('Enter the amount you want to transfer: '))
            if transfer <= balance:
                print(f'Transfer successfully {transfer}')
            else :
                print(f'Above your current amount in bank which is {balance}')

        elif transaction == '4':
            deposit = float(input('Enter the amount you want to deposit: '))
            total = deposit + balance
            print(f'Your total amount is {total}')
        else:
            print(f'Invalid input, please try again')
            continue
        another_transaction = input('Do you want to do another transaction? (y/n): ')
        if another_transaction.lower() == 'y':
            continue
        else:
            break


else:
    print('Please enter a valid pin')

print('Thank you for Banking with us')