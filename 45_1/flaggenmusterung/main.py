from PIL import Image
from os import listdir
from os.path import isfile, join

def readflag(filename:str):
    return Image.open(filename).convert("RGBA")

def compare_v1(flag1, flag2):
    pixel_scores = []
    width, height = max(flag1.width, flag2.width), max(flag1.height, flag2.height)
    #new_flag = Image.new("RGBA", (width, height), (0,0,0,0))
    for x in range(width):
        for y in range(height):
            f1_pixel = flag1.getpixel((x, y))
            f2_pixel = flag2.getpixel((x, y))
            alpha = max(f1_pixel[3], f2_pixel[3])
            pixel_similarity_score = abs(f1_pixel[0] - f2_pixel[0]) + abs(f1_pixel[1] - f2_pixel[1]) + abs(f1_pixel[2] - f2_pixel[2])
            if alpha > 0:
                pixel_scores.append(pixel_similarity_score)
            # n_pixel = (abs(f1_pixel[0] - f2_pixel[0]), abs(f1_pixel[1] - f2_pixel[1]), abs(f1_pixel[2] - f2_pixel[2]), alpha)
            # new_flag.putpixel((x, y), n_pixel)
    score = sum(pixel_scores) // (len(pixel_scores)*3)
    return score

def get_most_similar_flags(flag, flags_list):
    flag_object = readflag(flag)
    similarst = min((iter_flag for iter_flag in flags_list if iter_flag != flag), key=lambda x:compare_v1(flag_object, readflag(x)))
    return similarst

def compare_all_flags(flags_list):
    flag_object_lists = [readflag(flag) for flag in flags_list]
    scores = []
    for name1, flag1, idx1 in zip(flags_list, flag_object_lists, list(range(len(flags_list)))):
        for name2, flag2 in zip(flags_list[idx1:], flag_object_lists[idx1:]):
            if name1 == name2: continue
            sol = (name1, name2, compare_v1(flag1, flag2))
            print(*sol)
            scores.append(sol)
    return scores

if __name__ == '__main__':
    flag_files_list = ["flaggen/"+f for f in listdir("./flaggen") if isfile(join("./flaggen", f)) and f.endswith(".png")]
    # ['flaggen/Ägypten.png', 'flaggen/Albanien.png', 'flaggen/Algerien.png', 'flaggen/Andorra.png', 'flaggen/Angola.png', 'flaggen/Antigua und Barbuda.png', 'flaggen/Äquatorialguinea.png', 'flaggen/Argentinien.png', 'flaggen/Armenien.png', 'flaggen/Aserbaidschan.png', 'flaggen/Äthiopien.png', 'flaggen/Australien.png', 'flaggen/Bahamas.png', 'flaggen/Bahrain.png', 'flaggen/Bangladesch.png', 'flaggen/Barbados.png', 'flaggen/Belgien.png', 'flaggen/Belize.png', 'flaggen/Benin.png', 'flaggen/Bhutan.png', 'flaggen/Bolivien.png', 'flaggen/Bosnien und Herzegowina.png', 'flaggen/Botswana.png', 'flaggen/Brasilien.png', 'flaggen/Brunei.png', 'flaggen/Bulgarien.png', 'flaggen/Burkina Faso.png', 'flaggen/Burundi.png', 'flaggen/Chile.png', 'flaggen/Cookinseln.png', 'flaggen/Costa Rica.png', 'flaggen/Dänemark.png', 'flaggen/Demokratische Republik Kongo.png', 'flaggen/Deutschland.png', 'flaggen/Dominica.png', 'flaggen/Dominikanische Republik.png', 'flaggen/Dschibuti.png', 'flaggen/Ecuador.png', 'flaggen/Elfenbeinküste.png', 'flaggen/El Salvador.png', 'flaggen/Eritrea.png', 'flaggen/Estland.png', 'flaggen/Eswatini.png', 'flaggen/Fidschi.png', 'flaggen/Finnland.png', 'flaggen/Föderierte Staaten von Mikronesien.png', 'flaggen/Frankreich.png', 'flaggen/Gabun.png', 'flaggen/Gambia.png', 'flaggen/Georgia.png', 'flaggen/Ghana.png', 'flaggen/Grenada.png', 'flaggen/Griechenland.png', 'flaggen/Guatemala.png', 'flaggen/Guinea-Bissau.png', 'flaggen/Guinea.png', 'flaggen/Guyana.png', 'flaggen/Haiti.png', 'flaggen/Honduras.png', 'flaggen/Indien.png', 'flaggen/Indonesien.png', 'flaggen/Irak.png', 'flaggen/Iran.png', 'flaggen/Irland.png', 'flaggen/Island.png', 'flaggen/Israel.png', 'flaggen/Italien.png', 'flaggen/Jamaika.png', 'flaggen/Japan.png', 'flaggen/Jemen.png', 'flaggen/Jordanien.png', 'flaggen/Kambodscha.png', 'flaggen/Kamerun.png', 'flaggen/Kanada.png', 'flaggen/Kap Verde.png', 'flaggen/Kasachstan.png', 'flaggen/Katar.png', 'flaggen/Kenia.png', 'flaggen/Kirgisistan.png', 'flaggen/Kiribati.png', 'flaggen/Kolumbien.png', 'flaggen/Komoren.png', 'flaggen/Kosovo.png', 'flaggen/Kroatien.png', 'flaggen/Kuba.png', 'flaggen/Kuwait.png', 'flaggen/Laos.png', 'flaggen/Lesotho.png', 'flaggen/Lettland.png', 'flaggen/Libanon.png', 'flaggen/Liberia.png', 'flaggen/Libyen.png', 'flaggen/Lichtenstein.png', 'flaggen/Litauen.png', 'flaggen/Luxemburg.png', 'flaggen/Madagaskar.png', 'flaggen/Malawi.png', 'flaggen/Malaysia.png', 'flaggen/Malediven.png', 'flaggen/Mali.png', 'flaggen/Malta.png', 'flaggen/Marokko.png', 'flaggen/Marshallinseln.png', 'flaggen/Mauretanien.png', 'flaggen/Mauritius.png', 'flaggen/Mexiko.png', 'flaggen/Moldau.png', 'flaggen/Monaco.png', 'flaggen/Mongolei.png', 'flaggen/Montenegro.png', 'flaggen/Mosambik.png', 'flaggen/Myanmar.png', 'flaggen/Namibia.png', 'flaggen/Nauru.png', 'flaggen/Nepal.png', 'flaggen/Neuseeland.png', 'flaggen/Nicaragua.png', 'flaggen/Niederlande.png', 'flaggen/Nigeria.png', 'flaggen/Niger.png', 'flaggen/Niue.png', 'flaggen/Nordkorea.png', 'flaggen/Nordmazedonien.png', 'flaggen/Norwegen.png', 'flaggen/Oman.png', 'flaggen/Österreich.png', 'flaggen/Osttimor.png', 'flaggen/Pakistan.png', 'flaggen/Palästina.png', 'flaggen/Palau.png', 'flaggen/Panama.png', 'flaggen/Papua-Neuguinea.png', 'flaggen/Paraguay.png', 'flaggen/Peru.png', 'flaggen/Philippinen.png', 'flaggen/Polen.png', 'flaggen/Portugal.png', 'flaggen/Republik Abchasien.png', 'flaggen/Republik Kongo.png', 'flaggen/Ruanda.png', 'flaggen/Rumänien.png', 'flaggen/Russland.png', 'flaggen/Salomonen.png', 'flaggen/Sambia.png', 'flaggen/Samoa.png', 'flaggen/San Marino.png', 'flaggen/São Tomé und Príncipe.png', 'flaggen/Saudi-Arabien.png', 'flaggen/Schweden.png', 'flaggen/Schweiz.png', 'flaggen/Senegal.png', 'flaggen/Serbien.png', 'flaggen/Seychellen.png', 'flaggen/Sierra Leone.png', 'flaggen/Simbabwe.png', 'flaggen/Singapur.png', 'flaggen/Slowakei.png', 'flaggen/Slowenien.png', 'flaggen/Somalia.png', 'flaggen/Spanien.png', 'flaggen/Sri Lanka.png', 'flaggen/St. Kitts und Nevis.png', 'flaggen/St. Lucia.png', 'flaggen/St. Vincent und die Grenadinen.png', 'flaggen/Südafrika.png', 'flaggen/Sudan.png', 'flaggen/Südkorea.png', 'flaggen/Südsudan.png', 'flaggen/Surinam.png', 'flaggen/Syrien.png', 'flaggen/Tadschikistan.png', 'flaggen/Taiwan.png', 'flaggen/Tansania.png', 'flaggen/Thailand.png', 'flaggen/Togo.png', 'flaggen/Tonga.png', 'flaggen/Trinidad und Tobago.png', 'flaggen/Tschad.png', 'flaggen/Tschechische Republik.png', 'flaggen/Tunesien.png', 'flaggen/Türkei.png', 'flaggen/Turkmenistan.png', 'flaggen/Tuvalu.png', 'flaggen/Uganda.png', 'flaggen/Ukraine.png', 'flaggen/Ungarn.png', 'flaggen/Uruguay.png', 'flaggen/Usbekistan.png', 'flaggen/Vanuatu.png', 'flaggen/Vatikanstadt.png', 'flaggen/Venezuela.png', 'flaggen/Vereinigte Arabische Emirate.png', 'flaggen/Vereinigten Staaten von Amerika.png', 'flaggen/Vereinigtes Königreich.png', 'flaggen/Vereinte Nationen.png', 'flaggen/Vietnam.png', 'flaggen/Volksrepublik China.png', 'flaggen/Weißrussland.png', 'flaggen/Zentralafrikanische Republik.png', 'flaggen/Zypern.png']
    print(flag_files_list)

    firstflag = readflag(f'flaggen/{input("Flag1: ")}.png')
    secondflag = readflag(f'flaggen/{input("Flag2: ")}.png')
    #thirdflag = readflag('flaggen/Malawi.png')
    firstflag.show()
    secondflag.show()
    #thirdflag.show()
    print(compare_v1(firstflag, secondflag))
    exit()
    # most_similar = get_most_similar_flags(firstflag, flag_files_list)
    # print("Most similar flag:", most_similar)
    #
    # most_similar = readflag(most_similar)
    # most_similar.show()
    #
    # comp_score = compare_v1(readflag(firstflag), most_similar)
    # print("With a score of:", comp_score)


    flag_scores = compare_all_flags(flag_files_list)
    sorted_flag_scores = sorted(flag_scores, key=lambda x:x[2])

    with open("sorted_flags.txt", "a") as f:
        for element in sorted_flag_scores:
            e = " ".join([str(x) for x in element]) + "\n"
            f.write(e)
    print(sorted_flag_scores[:10])


