"""Домашняя работа №6"""


class Streamer:
    def live(self):
        return "Запускаю стрим! Подписывайтесь, ставьте лайки!"

    def earn(self):
        return "Заработал 500 донатов за 2 часа"


class TikToker:
    def live(self):
        return "Снимаю трендовый тикток под песню месяца!"

    def viral(self):
        return "Набрал 3 миллиона просмотров за сутки!"


class Mutant:
    def live(self):
        return "Я... я свечусь в темноте... это мой вайб..."

    def superpower(self):
        return "Летаю и стреляю лазерами из глаз"



class GlowStreamer(Streamer, Mutant):

    def ultimate_content(self):
        return (
            f"Суперстрим начинается! {self.live()} "
            f"{self.earn()} "
            f"Моя суперсила: {self.superpower()}"
        )

class ViralCyborg(TikToker, Mutant):

    def ultimate_content(self):
        return (
            f"Киборг захватывает интернет! {self.live()} "
            f"{self.viral()} "
            f"Суперспособность: {self.superpower()}"
        )

class DonateMage(Streamer, TikToker):

    def ultimate_content(self):
        return (
            f"Магия донатов! {self.live()} "
            f"{self.earn()} "
            f"А ещё: {self.viral()}"
        )

glow = GlowStreamer()
viral = ViralCyborg()
donate = DonateMage()

print("========== GlowStreamer ==========")
print("MRO:", GlowStreamer.mro())
print("Live:", glow.live())
print("Ultimate content:", glow.ultimate_content())


print("\n========== ViralCyborg ==========")
print("MRO:", ViralCyborg.mro())
print("Live:", viral.live())
print("Ultimate content:", viral.ultimate_content())


print("\n========== DonateMage ==========")
print("MRO:", DonateMage.mro())
print("Live:", donate.live())
print("Ultimate content:", donate.ultimate_content())



