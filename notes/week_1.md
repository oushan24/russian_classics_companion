# Week 1 notes

## Baseline queries

Corpus: 9 books, 7 488 passages (~200 words each), 2 032 620 tokens, 271 tokens/passage.
Baseline: `TfidfVectorizer(stop_words="english")` + cosine similarity, top 5.

| Query | Result quality | Why |
|---|---|---|
| `Raskolnikov axe pawnbroker` | **good**: all 5 hits are the murder scene in *Crime and Punishment* (#77, #89, #92, #101, #91; scores 0.321 to 0.214) | the name and the nouns occur literally in the text |
| `a woman throws a bundle of money into the fire` | **bad**: no relevant hit (top 5: *The Brothers Karamazov* #601, *The Idiot* #135, #4, #30, *Crime and Punishment* #533). The real scene (*The Idiot* #256-#260) ranks only **64th** (#256), 428th (#257) and below 700th for the rest | the scene does contain "money" and "fire", but they are common in the whole corpus, so they weigh little; the rare, distinctive words of the scene ("packet", "bank-notes", "smouldering") are not in the query; "bundle" matches other passages instead (*The Idiot* #4, a traveller's bundle); without stemming, "throws" does not match "threw" or "throw" |

## Time capsule (qwen2.5:1.5b, no corpus access)

**Question:** In Dostoevsky's The Idiot, what does Nastasya Filippovna do with the packet of banknotes at her party, and who is tempted to take it?

**Answer (qwen2.5:1.5b, via `python llm_check.py "..."`):**

In Dostoevsky's "The Idiot," Nastasya Filippovna, a prominent hostess and the wife of Vsevolod Ivanovich Roudin, plays a significant role. She is given a packet of banknotes during a party and is tempted by the party's host, Prince Ivolgin, to take the money. This act of giving and being tempted is a recurring theme in the novel, symbolizing the double life and double standards of the aristocracy of the time.

**Correct answer (The Idiot, Part I, ch. 16; Eva Martin's translation spells the names Nastasia Philipovna, Rogojin, Lebedeff, Ferdishenko):**
Rogojin brings a packet of a hundred thousand roubles. Nastasia Philipovna throws it into the fire and tells Gania that the money is his if he pulls it out with his bare hands. Lebedeff begs to be allowed to crawl into the fire for it, and Ferdishenko offers to pull it out with his teeth, but Gania, though desperately tempted, does not move and faints. She pulls the packet out with the tongs, leaves it to Gania and goes off with Rogojin.

**Verdict:** hallucinated. Nastasya is not anyone's wife and there is no "Roudin" (a Turgenev title) in the novel; "Prince Ivolgin" mixes up two characters (the prince is Myshkin, Ivolgin is Gania's family name); the fire, Rogojin and the bare-hands test are missing.
