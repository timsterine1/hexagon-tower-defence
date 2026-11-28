import math

TILE_LENGTH = 100

def calculate_hexagon_coordinates(x_pos, y_pos):
    coordinates = [] #x,y
    mouse_x = x_pos
    mouse_y = y_pos
    First_Layer_Left    =   mouse_x - (0.5 *TILE_LENGTH) , mouse_y + math.sqrt((TILE_LENGTH**2)-(0.5 * TILE_LENGTH)**2)
    First_Layer_Right   =   mouse_x + (0.5 *TILE_LENGTH),First_Layer_Left[1]
    Second_Layer_Left   =   mouse_x - TILE_LENGTH,mouse_y
    Second_Layer_Right  =   mouse_x + TILE_LENGTH,mouse_y
    Last_Layer_Left     =   First_Layer_Left[0],mouse_y - math.sqrt((TILE_LENGTH**2)-(0.5 * TILE_LENGTH)**2)
    Last_Layer_Right    =   First_Layer_Right[0],Last_Layer_Left[1]
    
    temp = [First_Layer_Left,First_Layer_Right,
            Second_Layer_Right,Last_Layer_Right,
            Last_Layer_Left,Second_Layer_Left]
    for i in temp:
        coordinates.append(i)
    return coordinates

def get_exact_tile_pos(tiles,midx,midy,mouse_pos):
    # tiles ist eine liste mit alles tiles die es auf dem spiel feld gibt
    mouse_x = mouse_pos[0]
    mouse_y = mouse_pos[1]
    smalest_tile_distance = 99999
    smalest_tile = None
    for tile in tiles:
        tile_x = tile[0]*TILE_LENGTH * 1.5 + midx
        tile_y = tile[1]*TILE_LENGTH * math.sqrt(3)*0.5 + midy 
        distance_x = (mouse_x - tile_x)**2
        distance_y = (mouse_y - tile_y)**2
        whole_distance = math.sqrt(distance_x + distance_y)
        if whole_distance < smalest_tile_distance:
            smalest_tile_distance = whole_distance
            smalest_tile = tile
    if smalest_tile_distance < TILE_LENGTH:
        return smalest_tile

    # Ich lasse meine notizen so stehen fuer diesen commit damit man meinen gedanken gang sehen kann 
    # und ich will auch zeigen dass ich das selber gemacht habe uind nicht irgendwei von chat oder so
    # die rechtschrieb fehler sind mir egal und habe par logikfehler beim schriben der funktion selber 
    # korrigiert 

    #ich muss das feld geben wo die maus den keurzesten weg zum mittelpunkt hat
    # wie bekomme ich den naechsten mittelpunkt? 
    # der mittelpunkt ist immer an den gleichen stellen also bei xpos*TileLenght* 1.5 und ypos * Tilelenght* square root aus 3
    # aus 0,0 wird 0,0 
    # aus 0,-2 wird 0,-173 aus 1,-1 wird 150,-86
    
    # also for tile in open tiles 
    #   middley = tile[1] * Tile lenght * sqare(3)
    #   middlex = tile[0] * tile lenght
    
    # und dan gucken welches der tile mitten am naechsten istr 
    # Wie finde ich den weg zu den anderen tiles?
    # ich habe die position meiner maus udn die position von den anderen tiles
    # ich berechne mti satz des pytagopras also meine maus x pos plus die xpos des tiles jeweils hoch 2
    # plus meine ypos hoch 2 und die ypos des tiles hoch 2 beides zusammen und dan die wurzel
    # und das fuer nicht jedes teil 
    # mh vll fuer jedes tile wo die mitte weiter wegh ist als tile lenght ?
    # ja weil der punkt der am wietesten weg ist ist ja maximal 100 weit vom punkt weg
    # mh aber wie mache ich das am besten 
    # ich rechne gakueb ich mh das ist mh 
