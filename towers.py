import gamestate as gs
class Money_farm:
    def __init__(self):
        self.money_cost = 100
        self.production_speed = 10 # 10 sec per production
        self.money_production = 50
        self.total_production = 0
        self.time_since_last_output = 0
    def produce_money(self):
        if self.time_since_last_output >= self.production_speed * 100: # * 100 for ms and division is slow
            gs.Money += self.money_production
            self.time_since_last_output = 0
        else:
            self.time_since_last_output += 1

        
        