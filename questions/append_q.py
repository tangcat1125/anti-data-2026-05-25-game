import json
import os

extra = [
    {"question": "台灣東部的『海岸山脈』與『中央山脈』之間夾著的平原稱為『花東縱谷』。", "answer": True, "explanation": "花東縱谷是歐亞板塊與菲律賓海板塊擠壓形成的狹長平原。"},
    {"question": "花蓮著名的『大理石』是因為石灰岩經過高溫高壓變質而成的。", "answer": True, "explanation": "大理石是變質岩的一種，由石灰岩變質而來。"},
    {"question": "台灣的氣候因為有北回歸線通過，所以全島都是熱帶氣候。", "answer": False, "explanation": "北回歸線以北是亞熱帶氣候，以南才是熱帶氣候。"},
    {"question": "『泥石流』的發生通常是因為山坡地被過度開發，失去水土保持能力。", "answer": True, "explanation": "過度砍伐森林種植淺根作物，會讓山坡地容易發生土石流。"},
    {"question": "新北市的『瑞芳區』過去因盛產黃金而繁榮，現在則是九份與金瓜石觀光區。", "answer": True, "explanation": "金瓜石與九份的礦業歷史是當地重要的文化資產。"},
    {"question": "台灣最大的島嶼是位於東部外海的綠島。", "answer": False, "explanation": "台灣周邊最大的離島是『澎湖本島』。"},
    {"question": "嘉義縣的阿里山以神木、日出、雲海、櫻花與高山茶聞名。", "answer": True, "explanation": "阿里山是台灣最具代表性的國際觀光景點之一。"},
    {"question": "台灣四面環海，最大的海港『高雄港』位於台灣的最北端。", "answer": False, "explanation": "高雄港位於台灣『西南部』。"},
    {"question": "『休耕』是指農田在一段時間內停止種植作物，讓土地休息恢復地力。", "answer": True, "explanation": "休耕期間通常會種植綠肥作物（如波斯菊、油菜花）來增加土壤養分。"},
    {"question": "花蓮的『豐年祭』是太魯閣族每年最重要的祭典。", "answer": False, "explanation": "豐年祭是『阿美族』感謝神明與祖先賜予豐收的傳統祭典。"},
    {"question": "台南市的『安平古堡』是西班牙人佔領台灣時建造的。", "answer": False, "explanation": "安平古堡（熱蘭遮城）是『荷蘭人』建造的。"},
    {"question": "高雄市的『六龜區』有著名的『十八羅漢山』，是由礫岩構成的特殊地形。", "answer": True, "explanation": "十八羅漢山有『台灣小桂林』之稱。"},
    {"question": "為了減少碳排放，我們應該多搭乘大眾運輸工具，少開私家車。", "answer": True, "explanation": "搭乘捷運、公車可以有效降低空氣污染與溫室氣體排放。"},
    {"question": "台灣的『高山症』通常發生在平地，是因為天氣太熱引起的。", "answer": False, "explanation": "高山症發生在『高海拔山區』，是因為空氣稀薄、氧氣不足所引起。"},
    {"question": "宜蘭縣三面環山，東臨太平洋，地形像一個畚箕，被稱為『蘭陽平原』。", "answer": True, "explanation": "蘭陽平原由蘭陽溪沖積而成，農業發達。"},
    {"question": "台灣的『水力發電』大多建立在水流平緩、沒有高低落差的平原地區。", "answer": False, "explanation": "水力發電需要『水位高低落差』的能量，所以多建在山區的河谷與水庫。"},
    {"question": "新竹市的『城隍廟』周邊聚集了許多傳統新竹美食，如貢丸湯與炒米粉。", "answer": True, "explanation": "城隍廟不僅是信仰中心，也是重要的小吃集散地。"},
    {"question": "台灣東部的海域較深，西部的海域較淺，因此西部多沙灘，東部多岩岸。", "answer": True, "explanation": "東部緊臨太平洋海溝，西部則是台灣海峽的淺大陸棚。"},
    {"question": "花蓮的『七星潭』因為有七個星星形狀的湖泊而得名。", "answer": False, "explanation": "七星潭以前的確有湖泊，但現在已被填平，我們現在看到的七星潭是一個美麗的新月形『海灣』。"},
    {"question": "『有機農業』是指在種植過程中不使用化學肥料與農藥的農業方式。", "answer": True, "explanation": "有機農業有助於保護土壤生態與消費者健康。"},
    {"question": "台灣的『西南氣流』通常在冬天帶來大量的降雨。", "answer": False, "explanation": "西南氣流通常在『夏天』伴隨梅雨或颱風引進，帶來致災性豪雨。"},
    {"question": "雲林縣的『古坑鄉』因為氣候與土壤適宜，是台灣著名的咖啡產地。", "answer": True, "explanation": "古坑咖啡與華山風景區是當地的觀光亮點。"},
    {"question": "苗栗縣的『大湖鄉』在每年冬季是盛產草莓的重鎮。", "answer": True, "explanation": "大湖草莓是台灣非常著名的冬季水果。"},
    {"question": "台灣的『人口老化』現象代表新生兒數量增加，老年人數量減少。", "answer": False, "explanation": "人口老化是指『老年人口比例增加，生育率下降（少子化）』。"},
    {"question": "屏東縣的『墾丁』地區因為地處熱帶，有豐富的珊瑚礁與熱帶季風林生態。", "answer": True, "explanation": "墾丁國家公園是台灣重要的熱帶生態保護區。"},
    {"question": "『水資源回收中心』（污水處理廠）的主要功能是將海水淡化變成飲用水。", "answer": False, "explanation": "污水處理廠是處理家庭或工業廢水，使其淨化後再排入河川或海洋，避免污染。"},
    {"question": "台東縣的『綠島』過去曾是關押政治犯的監獄，現在則是觀光與潛水勝地。", "answer": True, "explanation": "綠島的人權文化園區見證了台灣的歷史發展。"},
    {"question": "台灣西部的鐵路為了截彎取直，興建了『南迴鐵路』。", "answer": False, "explanation": "『南迴鐵路』是連接屏東與台東（南部與東部）的鐵路。"},
    {"question": "高雄市的『美濃』除了油紙傘，也盛產好吃的白玉蘿蔔。", "answer": True, "explanation": "白玉蘿蔔是美濃冬季的特色農作物。"},
    {"question": "台灣的『黑熊』胸前有V字型的白色斑紋，是台灣特有的保育類動物。", "answer": True, "explanation": "台灣黑熊多棲息在中高海拔的原始森林中。"},
    {"question": "新北市的『烏來』是泰雅族的聚落，有著名的溫泉與瀑布景觀。", "answer": True, "explanation": "烏來也是北部重要的原住民文化體驗區。"},
    {"question": "台灣的『茶葉』大多種植在炎熱的南部平原地區。", "answer": False, "explanation": "茶樹喜歡溫暖濕潤且排水良好的『丘陵或山坡地』，如阿里山、坪林、鹿谷等地。"},
    {"question": "花蓮的『石梯坪』是因為海浪不斷拍打海岸，侵蝕岩石所形成的海蝕地形。", "answer": True, "explanation": "海浪的差異侵蝕造就了石梯坪如階梯般的地貌。"},
    {"question": "嘉義的『布袋鎮』過去因為發達的曬鹽業被稱為鹽田的故鄉，現有高跟鞋教堂。", "answer": True, "explanation": "布袋鹽場過去是台灣重要的鹽產地。"},
    {"question": "台灣四面環海，所以在台灣任何地方往下挖都能挖出石油。", "answer": False, "explanation": "台灣缺乏能源礦產，絕大部分的石油與天然氣都必須仰賴進口。"},
    {"question": "台東縣的『蘭嶼』保留了達悟族傳統的半穴居建築與飛魚祭文化。", "answer": True, "explanation": "半穴居是達悟族為了防禦颱風強風而設計的傳統建築。"},
    {"question": "新竹的『九降風』是因為西南季風經過雪山山脈產生的焚風現象。", "answer": False, "explanation": "九降風是秋末冬初時強烈的『東北季風』。"},
    {"question": "『都會區』通常人口密集、工商業發達，交通網絡也比較完善。", "answer": True, "explanation": "這是都市發展的特徵，但同時也面臨房價高、交通擁擠等問題。"},
    {"question": "花蓮的『豐濱鄉』有著名的『親不知子海上古道』，建在險峻的斷崖上。", "answer": True, "explanation": "這條古道過去是原住民往來的險路，現在改建為觀光天空步道。"},
    {"question": "台灣的『外島地區』（如金門、馬祖）因為距離較遠，現在依然沒有機場，只能坐船。", "answer": False, "explanation": "金門、馬祖、澎湖等主要外島皆建有『機場』，搭乘飛機非常便利。"},
    {"question": "桃園市的『拉拉山』以生產品質優良的水蜜桃與神木群聞名。", "answer": True, "explanation": "拉拉山（達觀山）位於中高海拔，氣候適合溫帶水果生長。"},
    {"question": "台灣因為板塊擠壓，所以地質非常穩定，很少發生地震。", "answer": False, "explanation": "正因為板塊擠壓，台灣地層多斷層，地震『非常頻繁』。"},
    {"question": "花蓮的『瑞穗溫泉』水質富含鐵質，接觸空氣後會呈現黃濁色，被稱為生男之泉。", "answer": True, "explanation": "瑞穗溫泉與紅葉溫泉是花蓮南區著名的溫泉區。"},
    {"question": "台南市的『七股』除了有鹽山，還有廣大的潟湖地形，適合養殖蚵仔。", "answer": True, "explanation": "七股潟湖是台灣最大的潟湖，生態豐富。"},
    {"question": "『保護區』的設立是為了讓民眾可以隨意進出打獵與採摘稀有植物。", "answer": False, "explanation": "保護區是為了『禁止破壞與干擾』，以保護珍貴的動植物棲地與自然景觀。"},
    {"question": "台北市的『陽明山』舊稱『草山』，因為長滿了芒草。", "answer": True, "explanation": "秋天時陽明山的芒花隨風搖曳，是著名的景觀。"},
    {"question": "台灣的『養殖漁業』大多集中在東部海岸，因為那裡的海水比較深。", "answer": False, "explanation": "養殖漁業大多集中在『西部沿海』的淺灘與魚塭（如嘉義、台南）。"},
    {"question": "花蓮縣的『秀林鄉』面積非常廣大，甚至比許多台灣西部的縣市還要大。", "answer": True, "explanation": "秀林鄉是全台面積最大的鄉鎮（玉里是最大的鎮），太魯閣國家公園大部分位於此鄉。"},
    {"question": "『都市化』是指農村人口大量移往都市，造成都市範圍擴大與農村沒落的過程。", "answer": True, "explanation": "台灣在工商業起飛後，都市化現象非常明顯。"},
    {"question": "花蓮的『富里鄉』也是著名的稻米產區，與池上鄉相鄰。", "answer": True, "explanation": "富里鄉出產的富麗米品質極佳，是東部重要的米倉。"}
]

filepath = 'social_kanghsuan_g4_hometown.json'
if os.path.exists(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    data.extend(extra)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
    print(f"Appended 50 questions! Total is now {len(data)}.")
else:
    print("File not found!")
