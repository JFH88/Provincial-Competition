numberOfTeams = int(input())
powers = input().split()
powers = [int(x) for x in powers]
powers.sort()
print(powers[numberOfTeams])