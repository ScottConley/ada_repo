'''Pokemon class'''


class Pokemon():

    def __init__(self, Number, Name, Type1, Type2, Total, HP,
                 Attack, Defense, Sp_Attack, Sp_Defense,
                 Speed, Gen, Legendary):

        self.Number = int(Number)
        self.Name = Name 
        self.Type1 = Type1
        self.Type2 = Type2
        self.Total = int(Total)
        self.HP = int(HP) 
        self.Attack = int(Attack)
        self.Defense = int(Defense) 
        self.Sp_Attack = int(Sp_Attack)
        self.Sp_Defense = int(Sp_Defense)
        self.Speed = int(Speed)
        self.Gen = int(Gen)
        self.Legendary = bool(Legendary)
