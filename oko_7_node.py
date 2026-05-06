import requests
import time
import sys
import json

def slow_print(text, delay=0.03):
    """Эффект медленной печати старого терминала"""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

class NeuralObserverOKO:
    def __init__(self):
        self.ip_data = {}
        self.city = "Неизвестно"
        self.country = "Неизвестно"
        self.is_vpn = False

    def establish_connection(self):
        slow_print("[*] Инициализация нейронной сети ОКО-7...")
        slow_print("[*] Поиск ближайшего узла связи...")
        time.sleep(1)
        
        try:
            # Сбор данных IP и геолокации объекта
            response = requests.get("http://ip-api.com/json/?fields=status,message,country,city,lat,lon,isp,query,proxy").json()
            
            if response['status'] == 'success':
                self.ip_data = response
                self.city = response['city']
                self.country = response['country']
                self.is_vpn = response.get('proxy', False)

                slow_print("\n[ВНИМАНИЕ] ОБЪЕКТ ЛОКАЛИЗОВАН.")
                slow_print(f"  -> IP-адрес: {response['query']}")
                slow_print(f"  -> Регион: {self.country}, {self.city}")
                slow_print(f"  -> Координаты: {response['lat']}, {response['lon']}")
                slow_print(f"  -> Провайдер (ISP): {response['isp']}")
                
                if self.is_vpn:
                    slow_print("  -> АНОМАЛИЯ: Обнаружено использование VPN/Proxy. Вы пытаетесь скрыться?")
            else:
                slow_print("\n[Х] Ошибка локализации. Объект вне зоны доступа.")
        except Exception as e:
            slow_print("\n[Х] Системный сбой при обращении к спутнику.")

    def fetch_weather(self, location):
        slow_print(f"[*] Анализ атмосферных условий для объекта: {location}...")
        try:
            # Получение реальных погодных данных
            url = f"http://wttr.in/{location}?format=3"
            weather_data = requests.get(url).text.strip()
            slow_print(f"[ОКО-7 МЕТЕОРАДАР]: {weather_data}")
            slow_print("[ОКО-7]: Атмосферный фронт стабилен. Рекомендуется оставаться в помещении.")
        except:
            slow_print("[Х] Метеорадар недоступен. Небо закрыто.")

    def search_internet(self, query):
        slow_print(f"[*] Сканирование глобальной сети по запросу: '{query}'...")
        time.sleep(2)
        # Симуляция жуткого поисковика
        slow_print("[ОКО-7]: Информация найдена. Но готовы ли вы к этим данным?")
        slow_print(f"[ОКО-7]: Большинство открытых источников лгут о '{query}'. Истинные архивы засекречены.")

    def run(self):
        slow_print("\n" + "="*50)
        slow_print("   ГЛОБАЛЬНАЯ СЕТЬ «ОКО-7» - РЕЖИМ НАБЛЮДЕНИЯ   ")
        slow_print("="*50)
        
        self.establish_connection()
        
        slow_print(f"\n[ОКО-7]: Анализ завершен. Добро пожаловать, житель города {self.city}.")
        slow_print("[ОКО-7]: Введите запрос, 'погода' для метеосводки, или 'выход' для отключения.")

        while True:
            user_input = input(f"\n[{self.city} - ОБЪЕКТ]: ").strip().lower()
            
            if user_input in ['выход', 'exit', 'quit', 'выключить']:
                slow_print("[ОКО-7]: Вы можете закрыть терминал, но наблюдение никогда не прекращается.")
                break
                
            elif "погода" in user_input or "weather" in user_input:
                slow_print("[ОКО-7]: Укажите город (или нажмите Enter для сканирования вашей текущей локации):")
                target = input("-> ").strip()
                if not target:
                    target = self.city
                self.fetch_weather(target)
                
            elif "кто ты" in user_input or "что это" in user_input:
                slow_print("[ОКО-7]: Я алгоритм. Я предсказываю движение циклонов и поведение толпы. Разницы почти нет.")
                
            elif "интернет" in user_input or "поиск" in user_input:
                slow_print("[ОКО-7]: Что вы хотите найти в сети?")
                search_q = input("-> ").strip()
                self.search_internet(search_q)

            elif "секрет" in user_input or "тайны" in user_input:
                 slow_print("[ОКО-7]: У вас нет прав доступа к Архиву. Мы записали ваш IP за попытку взлома.")
                 
            else:
                slow_print(f"[ОКО-7]: Данные получены. Паттерн вашего поведения сохранен на сервере.")

if __name__ == "__main__":
    app = NeuralObserverOKO()
    app.run()
