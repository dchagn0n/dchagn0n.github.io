# converting types to binary
def msg_to_bin(msg):
    if isinstance(msg, str):
        return ''.join(format(ord(i), "08b") for i in msg)
    elif isinstance(msg, bytes) or isinstance(msg, np.ndarray):
        return [format(i, "08b") for i in msg]
    elif isinstance(msg, int) or isinstance(msg, np.uint8):
        return format(msg, "08b")
    else:
        raise TypeError("Input type not supported")
        
# Texte dans lequel nous allons cacher le message secret. 
text_origin = "Là, le long littoral, les lumières lunaire s’allongent lentement, laissant les lames languides lécher le sable lisse. Les lucioles légères luisent lentement, illuminant les larges lauriers luxuriants.\n\nLe vent léger, libre, libère les lilas lilasés, laissant leurs délicates fragrances flotter lentement. L’alizé siffle légèrement, levant les lames liquides, laminant les légers galets le long de l’eau limpide.\n\nLà-bas, dans la lande luxuriante, les lapins légers longent les lisières, laissant de longues lignes de légères empreintes. L’élan librement lancé longe les larges lagunes, là où les libellules luisantes lèchent la lumière liquide.\n\nL’univers lui-même, large et labyrinthique, laisse les âmes légères léviter librement, loin des liens lâches du réel. Là-haut, les lointaines lueurs des lointaines lucarnes laissent l’infini lentement livrer ses langages lumineux. Là, le long littoral, les lames languides lèchent le sable lisse, laissant une lueur laiteuse luire sous la lune. Les lucioles légères luisent lentement, illuminant les larges lauriers luxuriants. L’air, léger, libre, libère les lilas lilasés, laissant leurs délicates fragrances flotter langoureusement.\n\nLointain, le clocher solitaire lance lentement les lamentations languissantes de l’horloge. Les lumières lointaines luisent légèrement, laissant le silence languir longuement dans les lieux livides. L’horizon lactescent luit dans l’infini, livrant une lueur légère, là où les limbes lumineux laissent le mystère lentement s’allonger.\n\nLes légendes locales, lentes, labyrinthiques, laissent les lèvres livides languir d’effroi. Le labyrinthe légendaire, long, lacustre, lègue aux légions les luttes lugubres des âmes en allées. Là, les longues lamentations des lamentins lèchent le silence liquide des lacs lumineux.\n\nL’homme libre, la lanterne luisante levée, longe les lacets labyrinthiques, les lèvres livides, la lueur légère de la lune le guidant. Là, dans l’ombre languissante, le loup lugubre l’observe lentement, laissant la lumière luire sur son long pelage lustré. Lentement, la lande lui livre le lointain langage du silence.\n\nL’alchimiste lucide, laborieux, lit lentement les lignes laconiques laissées par les légions d’ancêtres. Les lettres lumineuses, lacées d’or liquide, livrent les lois légendaires, leçons de lumière et de labeur. Loin, les longues lamentations des âmes liées aux lieux laissés livrent une litanie lancinante.\n\nLes lanternes languissantes longent les larges lacets des landes lépreuses, léguant leur lumière liquide aux lointains lendemains. Là, lovées dans l’ombre, les longues lignes de lierre lèchent les lentilles laiteuses des lampadaires las.\n\nLà, lentement, les larmes liquides laissent les lèvres livides libérer les lourdes douleurs lovées dans l’abîme. L’éclat languissant des lacs lointains laisse le regard longuement léviter. La lumière liquide, libre, lègue à la lande son linceul lumineux.\n\nLonguement, lentement, la nuit laisse la lueur laiteuse léviter. L’aube, légère, lace l’azur lumineux, livrant lentement la litanie la plus longue du monde.Là, le long littoral, les lames languides lèchent le sable lisse, laissant une lueur laiteuse luire sous la lune. Les lucioles légères luisent lentement, illuminant les larges lauriers luxuriants. L’air, léger, libre, libère les lilas lilasés, laissant leurs délicates fragrances flotter langoureusement.\n\nL’alizé, limpide, soulève lentement les larges lamelles des feuillages las. Lente litanie de l’eau liquide qui lave les longs galets lissés. Là-bas, les lapins légers longent les lisières, laissant de longues lignes d’empreintes légères sur la lande luxuriante. L’élan librement lancé longe les lagunes laiteuses, là où les libellules luisantes lèchent la lumière liquide, laissant l’éclat limpide lentement léviter.\n\nLointain, le clocher solitaire lance lentement les lamentations languissantes de l’horloge. Les lumières lointaines luisent légèrement, laissant le silence languir longuement dans les lieux livides. L’horizon lactescent luit dans l’infini, livrant une lueur légère, là où les limbes lumineux laissent le mystère lentement s’allonger.\n\nLes légendes locales, lentes, labyrinthiques, laissent les lèvres livides languir d’effroi. Le labyrinthe légendaire, long, lacustre, lègue aux légions les luttes lugubres des âmes en allées. Là, les longues lamentations des lamentins lèchent le silence liquide des lacs lumineux.\n\nL’homme libre, la lanterne luisante levée, longe les lacets labyrinthiques, les lèvres livides, la lueur légère de la lune le guidant. Là, dans l’ombre languissante, le loup lugubre l’observe lentement, laissant la lumière luire sur son long pelage lustré. Lentement, la lande lui livre le lointain langage du silence.\n\nL’alchimiste lucide, laborieux, lit lentement les lignes laconiques laissées par les légions d’ancêtres. Les lettres lumineuses, lacées d’or liquide, livrent les lois légendaires, leçons de lumière et de labeur. Loin, les longues lamentations des âmes liées aux lieux laissés livrent une litanie lancinante.\n\nLes lanternes languissantes longent les larges lacets des landes lépreuses, léguant leur lumière liquide aux lointains lendemains. Là, lovées dans l’ombre, les longues lignes de lierre lèchent les lentilles laiteuses des lampadaires las.\n\nL’univers lui-même, large et labyrinthique, laisse les âmes légères léviter librement, loin des liens lâches du réel. Là-haut, les lointaines lueurs des lucarnes laissent l’infini lentement livrer ses langages lumineux.\n\nLà, lentement, les larmes liquides laissent les lèvres livides libérer les lourdes douleurs lovées dans l’abîme. L’éclat languissant des lacs lointains laisse le regard longuement léviter. La lumière liquide, libre, lègue à la lande son linceul lumineux.\n\nLonguement, lentement, la nuit laisse la lueur laiteuse léviter. L’aube, légère, lace l’azur lumineux, livrant lentement la litanie la plus longue du monde.Le vent léger, libre, libère les lilas lilasés, laissant leurs délicates fragrances flotter lentement. Là, lentement, les larmes liquides laissent les lèvres livides libérer les lourdes douleurs lovées dans l’abîme. L’éclat languissant des lacs lointains laisse le regard longuement léviter. La lumière liquide, libre, lègue à la lande son linceul lumineux."
text_origin = text_origin.lower()
print("Le texte qui va servir à cacher notre texte secret est: \n\n"+text_origin)

# Notre message secret. 
secret_message = "Je veux me cacher de tout." # A modifier si souhaité
secret_message += "#####"
print("\nLe message à cacher est le suivant: '"+ secret_message+ "'")


# Nous transformons le message secret en message binaire. 
# TODO: Transformer le message secret en message binaire. 
secret_bin = "01010110011011110111010101110011001000000110010001100101011101100110010101111010001000000110011001100001011010010111001001100101001000000110000101110000011100000110010101101100001000001110000000100000011011000110000100100000011001100110111101101110011000110111010001101001011011110110111000100000011100010111010101101001001000000111010001110010011000010110111001110011011001100110111101110010011011010110010100100000011001010110111000100000011000100110100101101110011000010110100101110010011001010010000001100001011101100110010101100011001000000111011001101111011101000111001001100101001000000111001101100101011000110111001001100101011101000010000001100101011011100010000001110000011000010111001001100001011011011110100001110100011100100110010100101110001000000010001100100011001000110010001100100011"
print("Le message secret en binaire: "+ secret_bin)

# Encodage:
# Nous allons faire la substitution avec des L minuscule pour les '0' 
# et les i majuscule pour les '1'

dataIndex = 0
dataLen = len(secret_bin)

# Un booleen pour indiquer si nous avons finit de parcourir le message secret. 
end_secret = False

new_text = ""
#Nous parcourons le texte dans lequel cacher le secret
for c in text_origin:
    if (dataIndex == dataLen) : 
    # Nous avons atteint la fin du secret à cacher donc nous devons stopper le parcours sur le secret. 
        end_secret = True

    # TODO: Completer les conditions afin de faire l'encodage.
    if not end_secret: # TODO
         new_text += "A" # several TODO
         
         dataIndex += 1 # Ne pas modifier
    else :
        new_text += c
if (dataIndex != dataLen):
    print("\nLe texte n'est pas assez grand pour cacher tout le message secret.\n")
    
print("Le texte encodé est le suivant:\n"+ new_text)   
            
            
# Decodage:
# Nous allons faire la substitution inverse afin de retrouver le message secret.

bin_data = ""
for c in new_text:
    # TODO: Faire les conditions pour retrouver le binaire du message secret
    bin_data += '0'

allBytes = [bin_data[i: i + 8] for i in range(0, len(bin_data), 8)]
decodedData = ""
for bytes in allBytes:
    decodedData += chr(int(bytes, 2))
    if decodedData[-5:] == "#####":
        decodedData = decodedData[:-5]
        break

print("\nLe message caché est : "+ decodedData)
            
