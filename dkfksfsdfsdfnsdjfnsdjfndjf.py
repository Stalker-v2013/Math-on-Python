import pygame #импортирую библиотеку pygame
import random #импортирую библиотеку random

pygame.init() #инициализирую pygame

screen = pygame.display.set_mode((600, 300)) #создаю окно размером 600 на 300
pygame.display.set_caption('Game r1') #даю название окну
myFont = pygame.font.Font('BpmfZihiKaiStd-Regular.ttf', 70) #создаю шрифт
myRusFont = pygame.font.SysFont('TimesNewRoman', 35) #создаю шрифт
myRusFont2 = pygame.font.SysFont('TimesNewRoman', 70)

with open('1000-most-common-words.txt', mode='r', encoding='UTF-8') as file: #Даю компьютеру файл с 1000 английских слов
	data = [line.strip() for line in file if line.strip()] #достаю из файла 1000 английских слов
easydata = [w for w in data if len(w) <= 4] #список с лёгкими словами
mediumdata = [w for w in data if len(w) in range(5, 7)] #список с не простыми, но и не трудными словами словами
harddata = [w for w in data if len(w) >= 7] #список с трудными словами

#переменные
score = 0
fails = 0.25
wtime = 232
stime = 232
afktime = 0
bword = ''
playerw = ''
blt = True

running = True
while running: #цикл (игра) остановится, как только переменная running станет равна False, либо пока его не остановят функцией break
	
	afktime = (wtime-stime)/1000 #считаю время от появления слова до сейчас в секундах
	scoresurf = myFont.render(str(score), True, 'Black')
	screen.fill('White')
	screen.blit(scoresurf, (260, 25))

	if afktime >= 60: #если время на печатание слова больше минуты - завершать цикл
		break

	if blt:
		stime = pygame.time.get_ticks() #получаю время когда слово было выдано в миллисекундах
		if score <= 50:
			word = random.choice(easydata)
		elif score <= 100:
			word = random.choice(mediumdata)
		else:
			word = random.choice(harddata)
		while bword == word: #цикл проверяющий слово на то, что оно не предыдущее
			if score <= 50:
				word = random.choice(easydata)
			elif score <= 100:
				word = random.choice(mediumdata)
			else:
				word = random.choice(harddata)

	if (wtime - stime)/1000 >= 2: #жду 2 секунды и убираю слово с экрана
		textsurf = myRusFont2.render(playerw, True, 'Black')
		screen.blit(textsurf, (200, 100)) #показываю на экране то, что печатает игрок
	textsurf = myRusFont2.render(word, True, 'Black') #создаю текст

	if (wtime - stime)/1000 <= 2: #если 2 секунды не прошло с появления слова, то продолжаю показывать его на экране
		screen.blit(textsurf, (150, 100))

	blt = False
	pygame.display.update() #обновляю кадр

	for event in pygame.event.get(): #компьютер получает информацию о том, что игрок делает сейчас
		if event.type == pygame.QUIT:
			running = False
			break

		if (wtime - stime)/1000 >= 2:

			if event.type == pygame.KEYDOWN:

				if event.key == pygame.K_RETURN:
					blt = True
					screen.fill('Black')

					if playerw == word:
						wtime = pygame.time.get_ticks()
						fails = 0.25
						score += max(1, 10 - int((wtime-stime)/1000-2)) #прибавляю очки
						textsurf = myRusFont.render(f'Ты напечатал слово за {round(((wtime-stime)/1000-2), 2)} секунды', True, 'White') #вывожу результат по времени на экран
						screen.blit(textsurf, (25, 100))

					else:
						fails += 0.05 #штраф за ошибку
						score -= round(score*fails)
						textsurf = myRusFont.render('Ты неверно напечатал слово', True, 'White')
						screen.blit(textsurf, (75, 100))

					scoresurf = myFont.render(str(score), True, 'White')
					playerw = ''
					screen.blit(scoresurf, (260, 25))
					pygame.display.flip()
					pygame.time.delay(2000)
					bword = word

				elif event.key == pygame.K_BACKSPACE:
					playerw = playerw[:-1]

				else:
					playerw += event.unicode
				afktime = 0

	wtime = pygame.time.get_ticks() #получаю сейчашнее время в миллисекундах

pygame.quit() #закрываю игру после завершения цикла