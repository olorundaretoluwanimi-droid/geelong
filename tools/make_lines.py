#!/usr/bin/env python3
"""Works Town Episode 3 — Ford Geelong. Script from the Episode 3 plan (eleven days, counted down, through the people), checked against FACTS.md.
Each chapter opens on the countdown (a split-flap chip: N DAYS LEFT, with its 2016 date) and goes back to a year; the narrator says both. Ends on a question.
Output: audio/lines.json and script.md. Entry: id, chapter, spoken text (numbers as words; place names spelt for the voice), caption lines.
Quote cards (Q) are silent: exact words of a sourced document; 'hold' = seconds."""
import json, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = 'elevenlabs_nQrhhugoT2bDFBfb4NDd'   # the Works Town narrator (Australian)
C, CARDS = [], {}
def L(ch, i, spoken, *subs): C.append((ch, i, spoken, list(subs)))
def Q(ch, i, hold, **card): C.append((ch, i, '', [])); CARDS[i] = dict(hold=hold, **card)

# ── cold open: the last engines ──
L('hook', 'h01', "On the twenty-sixth of September, twenty sixteen, about two hundred workers gathered around two engines at the end of a line in Geelong.",
  "On 26 September 2016, about two hundred workers", "gathered around two engines", "at the end of a line in Geelong.")
Q('hook', 'h02', 6.0, q=['Proudly built in Geelong', '26 September 2016'], who='The placard over the last two engines', role='FORD GEELONG ENGINE PLANT', src='As reported by WhichCar, 2016', kind='placard')
L('hook', 'h03', "They were the last engines Ford would ever build in Australia.", "They were the last engines Ford would ever build in Australia.")
L('hook', 'h04', "Eleven days later, the last Ford car was finished an hour up the road. Not one Geelong worker was in the room.",
  "Eleven days later, the last Ford car was finished", "an hour up the road.", "Not one Geelong worker was in the room.")
L('hook', 'h05', "Geelong is where Ford Australia began. For ninety-one years it built the heart of every Australian Ford: its engine. So how did the town where it all started end up watching the end on a screen?",
  "Geelong is where Ford Australia began.", "For ninety-one years it built the heart of every Australian Ford:", "its engine.", "So how did the town where it all started", "end up watching the end on a screen?")
L('hook', 'h06', "This is the story of the people who built it. A farmer's wife, a young designer, the families across the road, and the last three hundred. Every photograph is real, and every one is labelled with its place and its year.",
  "This is the story of the people who built it.", "A farmer's wife, a young designer,", "the families across the road, and the last three hundred.", "Every photograph is real,", "and every one is labelled with its place and its year.")
L('hook', 'h06b', "This is Geelong.", "This is Geelong.")
L('hook', 'h07', "This is Works Town.", "This is Works Town.")

# ── Before · Wadawurrung Country ──
L('wad', 'b01', "Before. Wadawurrung Country.", "Before · Wadawurrung Country")
L('wad', 'b02', "This is Corio Bay, on the western side of Port Phillip. It is Wadawurrung Country. The Wadawurrung people had a name for the land here: Jillang, a tongue of land. The city's name comes from it.",
  "This is Corio Bay, on the western side of Port Phillip.", "It is Wadawurrung Country.", "The Wadawurrung had a name for the land here:", "Djilang, “tongue of land”.", "The city's name comes from it.")
L('wad', 'b03', "To the north, the granite peaks of the You Yangs. Between them and the water, flat grassland, running down to a deep, sheltered bay.",
  "To the north, the granite peaks of the You Yangs.", "Between them and the water, flat grassland,", "running down to a deep, sheltered bay.")
L('wad', 'b04', "By the nineteen-twenties Geelong was a wool town, with a port, railways, and people looking for work. So why would a car company come here?",
  "By the 1920s Geelong was a wool town,", "with a port, railways, and people looking for work.", "So why would a car company come here?")

# ── 11 days left · 1925 · The wool store ──
L('d11', 'w01', "Eleven days left. Nineteen twenty-five. The wool store.", "11 days left · 1925 · The wool store")
L('d11', 'w02', "On the thirty-first of March, nineteen twenty-five, the Ford Motor Company named Geelong its Australian headquarters. It wanted the port, the railways, the land, and the workers.",
  "On 31 March 1925, the Ford Motor Company", "named Geelong its Australian headquarters.", "It wanted the port, the railways,", "the land, and the workers.")
L('d11', 'w03', "There was no factory yet. So Ford rented a wool store on the waterfront, owned by Dalgety, and set up a short assembly line inside it.",
  "There was no factory yet.", "So Ford rented a wool store on the waterfront, owned by Dalgety,", "and set up a short assembly line inside it.")
L('d11', 'w04', "On the first of July, nineteen twenty-five, the first Model T assembled in Australia rolled out of it. It cost about a hundred and eighty-five pounds. Locals called it the Dalgety.",
  "On 1 July 1925, the first Model T assembled in Australia", "rolled out of it.", "It cost about £185.", "Locals called it “the Dalgety”.")
L('d11', 'w05', "Meanwhile, on forty hectares of paddock north of the town, at Norlane, the real factory was going up.",
  "Meanwhile, on forty hectares of paddock north of the town,", "at Norlane, the real factory was going up.")
L('d11', 'w06', "By nineteen twenty-six, both buildings were finished. It was the first factory in Victoria built for mass production on an assembly line.",
  "By 1926, both buildings were finished.", "It was the first factory in Victoria", "built for mass production on an assembly line.")
L('d11', 'w07', "Brick fronts on Melbourne Road, saw-tooth roofs behind, the bay at the back door. Now the factory needed people. And one of them would build something Ford hadn't thought of.",
  "Brick fronts on Melbourne Road, saw-tooth roofs behind,", "the bay at the back door.", "Now the factory needed people.", "And one of them would build something Ford hadn't thought of.")

# ── 10 days left · 1932 · The letter ──
L('d10', 'l01', "Ten days left. Nineteen thirty-two. The letter.", "10 days left · 1932 · The letter")
L('d10', 'l02', "The Depression. On a farm somewhere in Victoria, a woman sat down and wrote to Ford's managing director in Geelong.",
  "The Depression.", "On a farm somewhere in Victoria, a woman sat down", "and wrote to Ford's managing director in Geelong.")
L('d10', 'l03', "Her family couldn't afford two vehicles. She wanted one they could drive to church on Sunday, and take the pigs to market in on Monday.",
  "Her family couldn't afford two vehicles.", "She wanted one they could drive to church on Sunday,", "and take the pigs to market in on Monday.")
L('d10', 'l04', "The letter was passed down to Ford's only designer. His name was Lew Bandt. He was twenty-two.",
  "The letter was passed down to Ford's only designer.", "His name was Lew Bandt. He was twenty-two.")
L('d10', 'l05', "Bandt took the front of a coupe, a car with a roof and wind-up windows, and joined it to a steel tray at the back. A car in the front. A truck behind.",
  "Bandt took the front of a coupe,", "a car with a roof and wind-up windows,", "and joined it to a steel tray at the back.", "A car in the front. A truck behind.")
L('d10', 'l06', "The Ford coupe utility went on sale in nineteen thirty-four, built in Geelong. When Henry Ford saw it, he gave it a name.",
  "The Ford coupe utility went on sale in 1934, built in Geelong.", "When Henry Ford saw it, he gave it a name.")
Q('d10', 'l07', 5.0, q=['“the kangaroo chaser”'], who='Henry Ford', role='ON THE AUSTRALIAN COUPE UTILITY', src='As recorded by Ford Australia, 2025')
L('d10', 'l08', "Australians just called it the ute. Bandt stayed at Ford for forty-six years. In nineteen eighty-seven he died at the wheel of a ute, a nineteen thirty-four one he'd restored, near Bannockburn, not far from Geelong.",
  "Australians just called it the ute.", "Bandt stayed at Ford for forty-six years.", "In 1987 he died at the wheel of a 1934 ute he'd restored,", "near Bannockburn, not far from Geelong.")
L('d10', 'l09', "The letter that started it hasn't survived. Nobody kept her name. Then came the war. What would happen to the factory?",
  "The letter that started it hasn't survived.", "Nobody kept her name.", "Then came the war.", "What would happen to the factory?")

# ── 8 days left · 1943 · Norman Lane ──
L('d8', 'n01', "Eight days left. Nineteen forty-three. Norman Lane.", "8 days left · 1943 · Norman Lane")
L('d8', 'n02', "In the Second World War, the Geelong plant built vehicles for the armed forces. Many of its own men had gone to fight.",
  "In the Second World War, the Geelong plant", "built vehicles for the armed forces.", "Many of its own men had gone to fight.")
L('d8', 'n03', "One local serviceman, Norman Lane, was captured when Singapore fell. He was sent to work on the Burma-Thailand railway as a prisoner of war. He died there in nineteen forty-three.",
  "One local serviceman, Norman Lane,", "was captured when Singapore fell.", "He was sent to work on the Burma–Thailand railway", "as a prisoner of war.", "He died there in 1943.")
L('d8', 'n04', "After the war, the empty paddocks north of the factory were given his name. Norlane. Who would come to live there?",
  "After the war, the empty land north of the factory", "was given his name. Norlane.", "Who would come to live there?")

# ── 7 days left · 1947 · Across the road ──
L('d7', 'a01', "Seven days left. Nineteen forty-seven. Across the road.", "7 days left · 1947 · Across the road")
L('d7', 'a02', "Thirty September, twenty sixteen. The local paper reports that no Geelong worker will be at the big farewell. To understand why that hurt, go back to nineteen forty-seven.",
  "30 September 2016.", "The local paper reports that no Geelong worker", "will be at the big farewell.", "To understand why that hurt, go back to 1947.")
L('d7', 'a03', "Australia wanted people, and Ford wanted workers. That year the Housing Commission began building a new suburb across the road from the factory: Norlane.",
  "Australia wanted people, and Ford wanted workers.", "That year the Housing Commission began building", "a new suburb across the road from the factory:", "Norlane.")
L('d7', 'a04', "There weren't enough builders or bricks. So more than twelve hundred of the houses came as prefabricated kits, from Holland and from France.",
  "There weren't enough builders or bricks.", "So more than 1,200 of the houses came as prefabricated kits,", "from Holland and from France.")
L('d7', 'a05', "The families came from further still. From Britain, the Netherlands, Italy, Yugoslavia. Many walked across the road to start at Ford.",
  "The families came from further still.", "From Britain, the Netherlands, Italy, Yugoslavia.", "Many walked across the road to start at Ford.")
L('d7', 'a06', "By nineteen fifty-three Ford was Geelong's biggest employer, with more than five thousand workers. Two years later a government photographer stood at the gate as a shift came out, and wrote a caption.",
  "By 1953 Ford was Geelong's biggest employer,", "with more than five thousand workers.", "Two years later a government photographer stood at the gate", "as a shift came out, and wrote a caption.")
Q('d7', 'a07', 7.0, q=['Migrant workers arriving at Ford Motor Works, Geelong.', 'About 54 per cent of the 4500 workers at Ford are migrants'],
  who='Commonwealth photographer', role='PHOTO CAPTION, 1955', src='NAA: A12111, 1/1955/16/12A')
L('d7', 'a08', "One of them was Branko Kacavenda. He came from Yugoslavia. In nineteen fifty-nine, after nine years in Australia, he was a machinist at the Geelong factory.",
  "One of them was Branko Kacavenda.", "He came from Yugoslavia.", "In 1959, after nine years in Australia,", "he was a machinist at the Geelong factory.")
L('d7', 'a09', "Locals had a name for the place. Fordtown. The factory on one side of the road, the families on the other.",
  "Locals had a name for the place. Fordtown.", "The factory on one side of the road,", "the families on the other.")
L('d7', 'a10', "So if the town and the factory had grown up together, why did the car leave?",
  "So if the town and the factory had grown up together,", "why did the car leave?")

# ── 5 days left · 1959 · The heart stays ──
L('d5', 'e01', "Five days left. Nineteen fifty-nine. The heart stays.", "5 days left · 1959 · The heart stays")
L('d5', 'e02', "Ford was planning a new car for Australia, the Falcon. It needed a bigger plant, closer to Melbourne. It built one at Broadmeadows, about an hour up the road.",
  "Ford was planning a new car for Australia, the Falcon.", "It needed a bigger plant, closer to Melbourne.", "It built one at Broadmeadows,", "about an hour up the road.")
L('d5', 'e03', "From nineteen fifty-nine, the cars were put together there. Geelong kept the engines, and the presses that stamped the panels.",
  "From 1959, the cars were put together there.", "Geelong kept the engines,", "and the presses that stamped the panels.")
L('d5', 'e04', "The Falcon's six-cylinder engines were cast and machined in Geelong. From nineteen seventy, the V8s too.",
  "The Falcon's six-cylinder engines", "were cast and machined in Geelong.", "From 1970, the V8s too.")
L('d5', 'e05', "And from two thousand and two, the Barra. A big, tough straight six that people still swear by. Plenty of them are still on the road.",
  "And from 2002, the Barra.", "A big, tough straight six that people still swear by.", "Plenty of them are still on the road.")
L('d5', 'e06', "So the town kept the heart, but not the car. For more than fifty years, that was enough. When did the end begin?",
  "So the town kept the heart, but not the car.", "For more than fifty years, that was enough.", "When did the end begin?")

# ── 3 days left · 2013 · Why it closed ──
L('d3', 'c01', "Three days left. Twenty thirteen. Why it closed.", "3 days left · 2013 · Why it closed")
L('d3', 'c02', "On the twenty-third of May, twenty thirteen, Ford Australia announced it would stop making cars and engines in Australia in October twenty sixteen.",
  "On 23 May 2013, Ford Australia announced", "it would stop making cars and engines in Australia", "in October 2016.")
L('d3', 'c03', "Five hundred and ten jobs would go at Geelong. Six hundred and fifty at Broadmeadows. Ford gave its reasons in its own words.",
  "510 jobs would go at Geelong.", "650 at Broadmeadows.", "Ford gave its reasons in its own words.")
Q('d3', 'c04', 7.5, q=['Our costs are double that of Europe', 'and nearly four times Ford in Asia'], who='Ford Australia', role='ANNOUNCING THE CLOSURE, 23 MAY 2013', src='As reported by GoAuto and Bloomberg', kind='ledger')
L('d3', 'c05', "Ford had been losing money on making cars here for years. It said its costs were too high, and the market too small, to keep going.",
  "Ford had been losing money on making cars here for years.", "It said its costs were too high,", "and the market too small, to keep going.")
L('d3', 'c06', "People still argue about who's to blame. Governments, the dollar, Detroit. We'll leave that to you. What's certain is that Ford wasn't the last.",
  "People still argue about who's to blame.", "Governments, the dollar, Detroit.", "We'll leave that to you.", "What's certain is that Ford wasn't the last.")
L('d3', 'c07', "Within a year, Holden and Toyota said they would close too. Both stopped building cars in October twenty seventeen.",
  "Within a year, Holden and Toyota said they would close too.", "Both stopped building cars in October 2017.")
L('d3', 'c08', "Ford gave its workers three years' notice, and a program to help them find new work. Three years to count down. What were the last days like?",
  "Ford gave its workers three years' notice,", "and a program to help them find new work.", "Three years to count down.", "What were the last days like?")

# ── Last day · 2016 · The screen ──
L('d0', 'f01', "Last day. Twenty sixteen. The screen.", "Last day · 2016 · The screen")
L('d0', 'f02', "By September twenty sixteen, about three hundred people were left at Geelong, down from five hundred and ten.",
  "By September 2016, about three hundred people", "were left at Geelong, down from 510.")
L('d0', 'f03', "On the twenty-sixth, the last two engines came off the line under that placard. About two hundred workers stood around them.",
  "On the 26th, the last two engines came off the line", "under that placard.", "About two hundred workers stood around them.")
L('d0', 'f04', "Then came the last car. On the seventh of October, at Broadmeadows, the final Falcon was finished, an X R six.",
  "Then came the last car.", "On 7 October, at Broadmeadows,", "the final Falcon was finished.")
L('d0', 'f05', "The Geelong workers weren't there. Ford set up a screen inside the Geelong plant so they could watch. Ford said the workers had asked for privacy.",
  "The Geelong workers weren't there.", "Ford set up a screen inside the Geelong plant", "so they could watch.", "Ford said the workers had asked for privacy.")
L('d0', 'f06', "About six hundred jobs ended that day, across both plants. About a hundred and twenty stayed on to take the factories apart.",
  "About six hundred jobs ended that day, across both plants.", "About 120 stayed on to take the factories apart.")
Q('d0', 'f07', 6.0, q=['“with magnificent dignity”'], who='A union official', role='ON HOW THE WORKERS HANDLED THE LAST DAY, 7 OCTOBER 2016', src='As reported by Reuters')
L('d0', 'f08', "Ninety-one years after the Dalgety. So what's left now?",
  "Ninety-one years after the Dalgety.", "So what's left now?")

# ── Now · What's left ──
L('now', 'm01', "Now. What's left.", "Now · What's left")
L('now', 'm02', "In twenty nineteen, the Pelligra Group bought the Geelong site, and gave it a new name: Fortek. The brick fronts on Melbourne Road are still there. Inside, there are new businesses.",
  "In 2019, the Pelligra Group bought the Geelong site,", "and gave it a new name: Fortek.", "The brick fronts on Melbourne Road are still there.", "Inside, there are new businesses.")
L('now', 'm03', "Ford didn't leave completely. It kept its research, design and engineering at the back of the North Geelong site, and it still designs and tests vehicles in Victoria.",
  "Ford didn't leave completely.", "It kept its research, design and engineering", "at the back of the North Geelong site,", "and it still designs and tests vehicles in Victoria.")
L('now', 'm04', "In twenty twenty-one, during the pandemic, the old plant became Geelong's mass vaccination centre. Some of the people working there had once worked for Ford.",
  "In 2021, during the pandemic,", "the old plant became Geelong's mass vaccination centre.", "Some of the people working there", "had once worked for Ford.")
L('now', 'm05', "Others went too. Alcoa's smelter at Point Henry, across the bay, closed in twenty fourteen. But Geelong didn't empty. It has kept on growing.",
  "Others went too.", "Alcoa's smelter at Point Henry, across the bay, closed in 2014.", "But Geelong didn't empty.", "It has kept on growing.")
L('now', 'm06', "Norlane is still across the road. Many of the families who came for Ford are still there. Still on Wadawurrung Country, as it always was.",
  "Norlane is still across the road.", "Many of the families who came for Ford are still there.", "Still on Wadawurrung Country, as it always was.")

# ── Close · The letter ──
L('close', 'z01', "Nobody kept her letter. Nobody kept her name. She wanted one vehicle, for church on Sunday and pigs on Monday.",
  "Nobody kept her letter. Nobody kept her name.", "She wanted one vehicle,", "for church on Sunday and pigs on Monday.")
L('close', 'z02', "Ninety years on, the thing she asked for is on Australian roads every day. Built, for most of its life, around a heart made in Geelong.",
  "Ninety years on, the thing she asked for", "is on Australian roads every day.", "Built, for most of its life,", "around a heart made in Geelong.")
L('close', 'z03', "Did someone in your family work at Ford in Geelong? Tell us which plant, and which years, in the comments.",
  "Did someone in your family work at Ford in Geelong?", "Tell us which plant, and which years, in the comments.")
L('close', 'z04', "Next time on Works Town: Yallourn.", "Next time on Works Town: Yallourn.")

# spoken-text fixes for the voice (captions keep the real spelling)
SAY = {'Wadawurrung': 'Wadda-wurrung', 'Kacavenda': 'Katcha-venda', 'Bandt': 'Bant', 'Pelligra': 'Pel-leegra', 'Corio': 'Core-eye-oh', 'Dalgety': 'Dal-getty', 'XR6': 'X R six'}
def say(s):
    for a, b in SAY.items(): s = s.replace(a, b)
    return s
os.makedirs(os.path.join(D, 'audio'), exist_ok=True)
json.dump([dict(id=i, chapter=ch, voice=V if sp else '', text=say(sp), subs=su, **({'card': CARDS[i]} if i in CARDS else {})) for ch, i, sp, su in C],
          open(os.path.join(D, 'audio', 'lines.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
names = {'hook': 'Cold open · The last engines', 'wad': 'Before · Wadawurrung Country', 'd11': '11 days left · 1925 · The wool store', 'd10': '10 days left · 1932 · The letter',
         'd8': '8 days left · 1943 · Norman Lane', 'd7': '7 days left · 1947 · Across the road', 'd5': '5 days left · 1959 · The heart stays',
         'd3': '3 days left · 2013 · Why it closed', 'd0': 'Last day · 2016 · The screen', 'now': "Now · What's left", 'close': 'Close · The letter'}
out, last = ['# The Last 11 Days of Ford Australia\'s First Factory — script', '',
             'Works Town, Episode 3. Follows the Episode 3 plan: eleven days, counted down, through the people. Each chapter opens on the countdown and a year and ends on a question. Quote cards are silent.', ''], None
for ch, i, sp, su in C:
    if ch != last: out += ['', f'## {names[ch]}', '']; last = ch
    if su: out.append(f'**{i}** ' + ' '.join(su))
    else:
        c = CARDS[i]; out.append(f'**{i}** *[on screen, silent]* “{" ".join(c["q"])}” — {c["who"]}, {c["role"]} ({c["src"]})')
open(os.path.join(D, 'script.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
w = sum(len(sp.split()) for _, _, sp, _ in C); print(len(C), 'lines', w, 'words', f'~{w / 145:.1f} min of speech', 'chars', sum(len(sp) for _, _, sp, _ in C))
long = [(i, s) for _, i, _, su in C for s in su if len(s) > 66]; print('long caption lines:', long)
