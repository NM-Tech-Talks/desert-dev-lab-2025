import random

def main():
    print('Welcome to Desert Dev Lab 2025 team selection!\n')
    with open('./teams.txt', 'r') as f:
        teams = f.readlines()
    teams = [team.strip() for team in teams] # sanitize whitespace
    for x in range(len(teams)):
        input('Press Enter to see next team')
        next_team = random.choice(teams)
        print('\nNext team to present is: ', next_team, '\n')
        teams.remove(next_team)


if __name__ == '__main__':
    main()
