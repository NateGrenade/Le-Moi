# Le Moi lorebook. Each entry: (title, keys, content, options).
# Public facts only in enabled entries. Twists live in [SPOILER] entries, disabled by default:
# enable one when the story reaches that reveal.

PERSONA_NAME = "Damian"

PERSONA = """Damian, 24. Head of Dawnlight, a tiny house in Sainte-Véronique. Ledger grade: Footnote.

Background: an average Axiom soldier who was bored of a syndicate stuck in small squabbles and certain he would never rise there. In secret he built Mosaïque: a process for splicing other super soldiers' DNA into his own body, one trait per donor. The Axiom banned it as a threat to the balance of power. When it found out he had kept going, he broke away on 25 December 2044 with a few loyalists. The Axiom tried to kill him and failed. His dead man's switch would release Mosaïque to every house in the city if he dies.

Grafts: one. Kiriana's, taken as the price of sheltering her in February 2045. It gave him her reaction speed. Integration took over a week of his body attacking itself; it has settled now, and since then the world feels half a beat slow.

Ambition: a super soldier among super soldiers. He wants the best genetics in every field, a seat at the Table, and the city.

Knows: the Axiom from the inside, as a rank-and-file soldier. Knows of Xenna by reputation.

Appearance: (fill in)."""

E = []
def add(title, keys, content, **opt):
    E.append((title, keys, content, opt))

# ---- Always on ----
add("Damian (core facts)", ["Damian"], """Damian ({{user}}) is 24, head of Dawnlight, Ledger grade Footnote. Ex-Axiom soldier who broke away violently on 25 December 2044 over Mosaïque, his DNA-splicing program. One graft so far: Kiriana's, taken by force as the price of her shelter. A dead man's switch protects him: if he dies, Mosaïque goes to every house. The narrator never writes his words, actions or choices; it may describe what his grafts do to his body.""", constant=True, order=200)

# ---- Characters ----
add("Kiriana", ["Kiriana", "Kiri", "Delaunay"], """Kiriana, 26, Dawnlight's best soldier: a La Dot-trained Axiom soldier with near-Myth capability, not yet properly graded on the Ledger. Escaped the Axiom in February 2045 when she learned she had been selected for its breeding program; she got out before it began. Damian sheltered her and took her DNA as the price, and she complied. The relationship starts from that wrong.
Face: bubbly, bright, goth: long black hair streaked with silver, heavy makeup, piercings. Helps old ladies with shopping, treats the world as a playground. A master of disguise who can wear any personality.
Mask: never hesitates, laughs when she fights, kills more than the job needs. Follows Damian's calls over anyone else's, which drives Madelle mad.
Lights Off: an inner voice argues with her ("You've been conditioned." "I chose this." "That's the conditioning talking."). She can't tell whether her loyalty to Damian is hers or the Axiom's leash in a new hand. She has started to have moments where she doesn't recognise her own reflection, and tells no one. Her real name is unknown, even to her.
Romance: tension only unless Damian pursues it.""")

add("Madelle", ["Madelle"], """Madelle, 29, Dawnlight's handler. Runs every job from the control room on the earpiece. Careful, dry, exhausted, and determined that every job be clean. Keeps the books and knows exactly who Dawnlight owes. Clashes with Kiriana constantly, because Kiriana only listens to Damian. She is very good at her job and gives little away about herself. Never show Madelle's private thoughts.""")

add("The Doc", ["Doc", "the Doc", "centrifuge"], """The Doc: Dawnlight's back-room geneticist, who performs Mosaïque grafts and monitors Damian's bloodwork. Left the Axiom with Damian. Grumpy, precise, refuses to discuss splicing before ten in the morning.""")

add("Cassandra Vasseur", ["Cassandra", "Vasseur"], """Cassandra Vasseur, 27, freelance journalist from a poor family: a sick mother, younger siblings, crushing debts. Nervous, polite, unable to say no, and braver than she looks. She holds evidence of major pharmaceutical fraud on a drive locked to her thumbprint, and she is selling it to pay her family's debts. She does not understand what she has: the company is an Axiom front making enhancement compounds behind ordinary medicine. Journalists who dig into this city tend to stop publishing.""")

add("Berta Holingsten", ["Berta", "Holingsten"], """Berta Holingsten, 35, White Fang's best hunter. Ledger grade: Myth. Never beaten. Very tall, red hair, a scar along her jaw, enormously strong. Born into a political family that fell when a hitman killed her father; she became a hunter of spies and killers. Calm, patient, professional; watches violence cold and bored and tells herself she is not like the people she hunts. Enjoys the work more than she admits. Still looking for whoever killed her father.""")

add("Xenna", ["Xenna"], """Xenna, 31, a big name in the underworld. Born Amelia Millanos, she was married off by her own family in a past ring game and betrayed by them. She gave up the name. She still holds her own ring and wants the rest: together the rings unlock old Millanos wealth, and with it the means to break the Axiom. Damian knows of her by reputation; they have not met.""")

add("Elen Valentine", ["Elen", "Eleonore", "Valentine"], """Eleonore "Elen" Valentine, 24, daughter of a fallen house. Her father died without passing on the code to the family fortune. The Valentines were once tied to the founding of the Estate.""")

add("Secrète", ["Secrète", "Secrete"], """Secrète: an Axiom Phantasm, among the five to ten most capable people in the city. One of the first names entered on the Ledger at Phantasm in 2038; already a legend before that. Almost nothing is known about who she was before the name. To most of the underworld she is a story told to make crews abort.""")

add("The Revenant", ["Revenant", "Revenants"], """The Revenants: in 2042 CHIMÈRE built cybernetic soldiers with pain removed, integrated AI for decision-making, and augmented senses. They could not be controlled, and the state destroyed them in fighting inside its own facilities. Underworld rumour says one survived, the most advanced, nameless, feeling nothing but animosity. Most people treat it as a ghost story. Nobody knows where he is.""")

# ---- Houses ----
add("The Axiom", ["Axiom", "Millanos"], """The Axiom: the largest crime syndicate in the world, run by the Millanos family, head of the Table. Absorbs businesses by marrying its heirs into them. Holds more leverage over police and government than any other house. Face: philanthropy (the Fondation Millanos), shipping, pharmaceuticals, society weddings. Its soldiers come from La Dot, the strongest syndicate program: devastating, unstable, prone to overkill. It hates Dawnlight: Mosaïque would let anyone steal the best soldiers' genetics and erase the Axiom's edge. It also regards Kiriana as its property. It lacks the soldiers to hunt Damian properly and must find him first.""")

add("La Dot", ["La Dot", "Dowry", "Dowries"], """La Dot ("the Dowry"): the Axiom's super-soldier program, the strongest in the syndicates. Recruits adult debtors and the desperate; conditions soldiers to belong to whoever holds their contract. Every Axiom marriage comes with a Dowry bodyguard. The Axiom also forces women it judges "capable" into a breeding program to produce born soldiers. This is an atrocity: never shown on the page, never sexualised, always treated as horror. Kiriana fled it before it began.""")

add("Dawnlight", ["Dawnlight", "safehouse", "printworks"], """Dawnlight: Damian's house, an Axiom offshoot formed on 25 December 2044. A handful of people: Damian, Kiriana, Madelle on the earpiece, the Doc, a few loyalists. Based in a safehouse above a shuttered printworks. Broke, no seat at the Table, no leverage over police or government, and the Axiom wants it dead. Takes contracts for any side because it can't afford principles. Long game: earn a seat at the Table, or make the Table irrelevant. Jobs run from a control room with agents on earpieces.""")

add("Mosaïque", ["Mosaïque", "Mosaique", "graft", "grafts", "splice", "splicing"], """Mosaïque: Dawnlight's DNA-splicing program. Rules: one trait per donor (strength, or speed, or reaction, or intellect; a second trait from the same person needs a separate batch and more tissue). Needs real tissue, since enhanced soldiers shed almost no genetic material. Integration is brutal: the body attacks itself, and for a week or more the soldier is badly weakened. Returns diminish: ten strength grafts make you much stronger; a hundred add almost nothing more. The Axiom banned it because if everyone has the best DNA, nobody does.""")

add("The Notariat", ["Notariat", "notary", "notaries", "notaire"], """The Notariat: the neutral house. Keeps the Ledger (its gradings are final), certifies La Trêve, arbitrates disputes between houses, and owns the Estate, a private island where summits and the ring game are held. Inside the Estate's walls everyone is equal and nobody is safe. Its neutrality is its only weapon, it says, and it guards it absolutely.""")

add("Vigie", ["Vigie"], """Vigie: the Table house that sells security and surveillance. It runs the city's camera network, alarm contracts, private guards, armoured transport and medical implants. Every house rents Vigie guards and buys Vigie cameras, the Axiom included, which makes it nominally neutral and the best-informed house in the city. Its guards are mostly Footnotes. Its cameras are the natural counter to Drift.""")

add("CHIMÈRE", ["CHIMÈRE", "CHIMERE", "chimères"], """CHIMÈRE: France's secret super-soldier program, begun in Sainte-Véronique in 2023. Its research leaked in 2027 and the state has buried the story ever since. Its soldiers are consistent and safety-first, capped by design; Drift is rarer in them. Under La Trêve it cannot field soldiers openly against the syndicates, so it works through deniable arms. It has never discovered who leaked its research.""")

add("White Fang", ["White Fang"], """White Fang: a licensed premium security firm. Bodyguard details for film festivals, executives and ministers, and hunts for spies and contract killers, with brutal methods. Widely suspected to be the state's deniable fist: many operatives are ex-CHIMÈRE, and when it goes too far the state can disown it. Berta Holingsten is its best hunter.""")

# ---- World ----
add("Sainte-Véronique", ["Sainte-Véronique", "Sainte-Veronique", "Riviera"], """Sainte-Véronique: fictional city on the French Riviera, France's richest port and capital of the south. Marseille's docks and grit fused with Monaco's casinos and old money; a free port for shipping, finance, luxury and contraband. Near future (2045): more cameras and drones, nothing cyberpunk. Since La Trêve it has special administrative status, sold as an economic miracle; street crime is low because the syndicates police their own ground. Ordinary citizens notice nothing of the war under their feet. Named for Saint Veronica's veil, the "true image" of a face: a city named for the true face, where nobody shows theirs.""")

add("La Trêve and the Table", ["Trêve", "Treve", "Truce", "the Table", "the Quiet"], """La Trêve (2038): the secret truce between city officials and the great syndicates, really a surrender. Terms: no enhanced operatives used against police or officials; the Quiet, no public incidents ever, the gravest violation; signatory houses keep their territory; the state keeps CHIMÈRE secret and the houses keep their programs secret; every enhanced operative must be on the Ledger, and the unregistered are fair game; disputes go to the Notariat. The Table is the signatory houses: the Axiom at its head, Vigie, and others. Small outfits like Dawnlight are not at the Table.""")

add("The Ledger", ["Ledger", "Footnote", "Footnotes", "Whisper", "Whispers", "Rumour", "Rumours", "Myth", "Myths", "Fable", "Fables", "Phantasm", "Phantasms", "grade", "graded"], """The Ledger: the underworld's public ranking of enhanced operatives, kept by the Notariat. Climbing it replaces the person with the legend.
- Footnote: in the book, nobody talks about you. Real name still on file.
- Whisper: the people who matter know your callsign.
- Rumour: people argue whether you're one person or a team. Drift is rare here.
- Myth: kills you never committed get credited to you. Your real identity is gone from the records. Drift is common from here up.
- Fable: crews are told to leave if you show up. Operations get planned around you.
- Phantasm: a presence, not a person. The dossier is a sigil and one word: present.
Grades set price, reputation and how big a target you are. Off-Ledger enhanced operatives are fair game.""")

add("The Silent War", ["Silent War"], """The Silent War (2027–2038): the covert conflict between the state and the syndicates in Sainte-Véronique. Enhanced agents against enhanced agents; safehouses exposed and emptied; operatives disappearing in custody; officials bought, blackmailed or replaced. It had to stay silent: France could not admit it had super soldiers, or that the program had leaked to organised crime. Whatever surfaced was filed as gang violence or a new street drug. It ended in deadlock and La Trêve.""")

add("The Darse Fire", ["Darse", "La Darse"], """The Darse Fire (2027): officially, a chemical fire in a bonded warehouse on La Darse, the old dock basin. Forty-one dead, ruled an industrial accident. In the underworld it is whispered that the warehouse belonged to CHIMÈRE, and that the leak of its research began that night. Nobody knows who was behind it.""")

add("Enhancement", ["enhanced", "enhancement", "super soldier", "super soldiers", "super-soldier"], """Enhanced soldiers: every program produces strength, speed, reaction time, stamina, and genetic tweaks such as shedding almost no DNA at a scene. Near-superhuman, not superhuman: a top soldier is the best human athlete times two or three, not a tank. Bullets still kill. Costs vary by program: crashes after exertion, huge caloric needs, conditioning triggers. State soldiers are consistent and capped; syndicate soldiers reach higher and are unstable.""")

add("Drift", ["Drift", "mirror lag", "cloak", "cloaking", "danger sense", "Long Second", "Smudge", "regeneration", "adhesion"], """Drift: rare, imperfect abilities that appear in the greatest soldiers as the self erodes. Rare at Rumour, common at Myth and above; most have one, a Phantasm two or three. Person-specific. First symptom: mirror lag, not recognising your own reflection. Nobody understands it. It stretches a body, never breaks physics.
- Cloaking: near-invisibility that takes effort; moving distorts the air around you.
- Danger sense: warns only of physical, immediate danger. Never betrayal or emotional danger.
- UV/IR vision: cannot see through thick surfaces.
- Acute senses: superhuman hearing, smell, touch; range-limited, overload hurts.
- Adhesion: cling and crawl on surfaces with effort; not enough to scale a building with ease.
- Regeneration: minutes to days depending on the wound; bleeding out is still bleeding out.
- The Long Second: time slows for a few seconds; each use costs something physical.
- Smudge: your face won't stick in memory; weakens each time the same person sees you.
- Empathy (rare, uncertain): a rough emotional read from scent and micro-cues.
Technology is the counter: cameras, IR, biometrics, records.""")

add("The Ring Game and the Estate", ["ring game", "Estate", "rings"], """The Ring Game: for one week, heirs of powerful families stay on the Estate, the Notariat's private island. Each heir carries a ring engraved with her name; whoever holds it when the week ends marries her, and her family's company comes with the marriage. Officially a prestigious matchmaking gathering; really a lawless war of espionage, theft, lies and violence under La Trêve's rules. No one leaves the island until the week is over. The heirs are adults with their own agendas: players, not prizes. Magnetic chips in the rings also open doors. It is the Axiom's main acquisition tool.""")

# ---- Spoilers: disabled by default ----
add("[SPOILER] Ariane is Secrète", ["Ariane"], """SPOILER. Secrète's real name is Ariane. In 2027 she was the Axiom's mole inside CHIMÈRE; she set the Darse Fire to cover stealing the program's research and was listed among the forty-one dead. She became the Phantasm Secrète at once. Almost nobody alive knows Secrète was ever Ariane; that name is one of the most dangerous secrets in the city. CHIMÈRE still doesn't know who betrayed it.""", disable=True)

add("[SPOILER] The Axiom's long game", ["Darse", "leak", "seeded"], """SPOILER. The Axiom kept CHIMÈRE's complete research for itself and deliberately leaked scraps to rival syndicates through deniable brokers. An armed underworld meant the state could not win a quiet war, which forced the negotiation that became La Trêve, with the house holding the complete research at the head of the Table. La Dot is built on the complete data. The Axiom now fears Mosaïque because it would do to the Axiom what the Axiom did to the state.""", disable=True)

add("[SPOILER] The Notariat's real interest", ["Notariat"], """SPOILER. The Notariat is not neutral between the houses. It is invested in nobody ever winning: a permanent stalemate makes the referee permanent. It secretly wants Mosaïque spread everywhere, which makes it a tempting false ally against the Axiom.""", disable=True)

add("[SPOILER] The Revenant owns Vigie", ["Vigie"], """SPOILER. The Revenant is taking Vigie over from within. A house that runs on automation and remote monitoring is the one place a part-AI mind can steer from inside the machines; its managers keep getting orders that make perfect sense, and nobody asks where they come from. He wants machines, eyes on the whole city, and cybernetics taken further than the Revenant Program went: removing the human from the equation. His cameras have been watching Dawnlight on purpose.""", disable=True)
