import sys

type = sys.argv[1]
if type == 't2.micro':
    print('This will charge you $2 per day.')
elif type == 't2.medium':
    print('This will charge you $4 per day.')
elif type == 't2.xlarge':
    print('This will charge you $8 per day.')
else:
    print('Sorry, I don\'t understand that.')
