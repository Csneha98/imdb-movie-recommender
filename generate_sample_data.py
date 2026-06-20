"""
Sample Dataset Generator
Creates a demo CSV file with fictional 2024 movie entries
for testing the recommender without running the scraper.
"""

import os
import pandas as pd

SAMPLE_MOVIES = [
    ("Dune: Part Two", "Paul Atreides unites with Chani and the Fremen while on a warpath of revenge against the conspirators who destroyed his family."),
    ("Deadpool & Wolverine", "Deadpool is offered a chance to join the Time Variance Authority but soon teams up with Wolverine to save the multiverse."),
    ("Inside Out 2", "Riley enters adolescence and her mind headquarters must make room for a new, more complicated set of emotions."),
    ("Alien: Romulus", "A group of young space colonizers face the most terrifying life form in the universe while scavenging an abandoned space station."),
    ("Twisters", "A young storm chaser teams up with a reckless social media personality to develop a device to neutralise deadly tornadoes."),
    ("Kingdom of the Planet of the Apes", "Many generations after the reign of Caesar, an ape ruler builds an empire, forcing a young ape to journey to discover who he truly is."),
    ("A Quiet Place: Day One", "As New York City is invaded by alien creatures who hunt by sound, a woman named Sam fights to survive among the chaos."),
    ("Godzilla x Kong: The New Empire", "Kong and Godzilla must team up against a colossal undiscovered threat hidden within our world as the boundaries of Hollow Earth are tested."),
    ("Furiosa: A Mad Max Saga", "A young Furiosa is snatched from the Green Place of Many Mothers and falls into the hands of a great biker horde led by the Warlord Dementus."),
    ("The Fall Guy", "A stuntman falls for the film's director while investigating the disappearance of the movie's lead actor on a blockbuster production."),
    ("Trap", "A father brings his teenage daughter to a pop concert, only to discover that the venue is a trap set to catch a serial killer."),
    ("Longlegs", "FBI agent Lee Harker investigates a series of unsolved murders linked to a mysterious occult serial killer with an unusual connection to the crimes."),
    ("Speak No Evil", "A family accepts an invitation to a holiday retreat with acquaintances, only to be drawn into a disturbing game of social manipulation."),
    ("The Substance", "A faded celebrity discovers a black-market drug that creates a perfect, younger version of herself — with dangerous consequences."),
    ("Conclave", "A powerful cardinal oversees a secretive conclave process to elect a new pope, uncovering scandalous secrets within the Vatican."),
    ("Heretic", "Two young missionaries are confronted by a curious man who challenges their faith, trapping them in a deadly game of belief."),
    ("Wicked", "Elphaba and Glinda discover their unlikely friendship in the land of Oz before their lives take them on different paths as Wicked Witch and Good Witch."),
    ("Gladiator II", "Lucius fights as a gladiator in the Roman Colosseum to reclaim his honor and avenge his family, confronting the corrupt rulers of Rome."),
    ("Joker: Folie à Deux", "Arthur Fleck resides in Arkham Asylum and falls in love with a woman named Harley Quinn while awaiting trial for his crimes as the Joker."),
    ("Moana 2", "Moana must sail to the far seas of Oceania to find a group of her people who are not connected to the land of Motunui."),
    ("Sonic the Hedgehog 3", "Sonic, Knuckles and Tails must face a powerful new adversary Shadow the Hedgehog who is allied with Dr Robotnik's grandson."),
    ("Mufasa: The Lion King", "The origin story of Mufasa, exploring how the orphaned cub rose through the ranks to become the great king of Pride Rock."),
    ("Red One", "After Santa Claus is kidnapped, the North Pole's top security guard must team up with the world's most notorious bounty hunter to save Christmas."),
    ("Kraven the Hunter", "Sergei Kravinoff, son of a Russian billionaire, becomes the greatest hunter in the world and battles supernatural forces threatening the world."),
    ("Captain America: Brave New World", "Sam Wilson, the new Captain America, finds himself in the middle of a political incident threatening to launch a global war."),
    ("Borderlands", "A ragtag group of misfits embark on a treacherous quest across a planet crawling with monsters and bandits in search of a mythical vault."),
    ("Argylle", "A reclusive author discovers her fictional spy novels contain real intelligence secrets, pulling her into an actual espionage operation."),
    ("The Ministry of Ungentlemanly Warfare", "A secret Allied mission during World War II uses a group of highly skilled soldiers to sabotage German supply lines in Africa."),
    ("Civil War", "A team of journalists travel across a war-torn America during a second civil war, trying to document the conflict and reach Washington D.C."),
    ("Challengers", "A tennis star tries to revitalize her career while her husband's ex-girlfriend and former best friend becomes his next opponent."),
    ("Hit Man", "A professor moonlights as a fake hit man for sting operations, but complicates his work when he falls for a beautiful woman who hired him."),
    ("MaXXXine", "Aspiring actress Maxine Minx pursues Hollywood stardom in 1980s Los Angeles while a vicious serial killer stalks Hollywood's dark underbelly."),
    ("Strange Darling", "A one-night stand between a thrill-seeking woman and a dangerous drifter spirals into a deadly cross-country chase."),
    ("Nightbitch", "A woman abandons her career to become a stay-at-home mother and begins to suspect she is turning into a dog."),
    ("Anora", "A young sex worker from Brooklyn marries the son of an oligarch and suddenly has to fight to keep her marriage intact."),
    ("The Brutalist", "A visionary architect flees Hungary for America, but struggles to reconcile his artistic ambitions with the compromises of success."),
    ("Nosferatu", "A Gothic tale of obsession between a haunted young woman in 19th century Germany and the ancient Transylvanian vampire who stalks her."),
    ("Queer", "An American expatriate living in 1950s Mexico City becomes obsessed with a fellow expatriate in a hazy, drug-fueled haze."),
    ("Babygirl", "A high-powered CEO puts her career and marriage on the line when she begins a torrid affair with her much younger intern."),
    ("Maria", "A biopic following the life of legendary opera singer Maria Callas during the final days of her life in 1970s Paris."),
    ("September 5", "The story of the ABC Sports team who covered the 1972 Munich Olympics massacre, broadcasting the terrorist attack live around the world."),
    ("Small Things Like These", "A coal merchant in a small Irish town challenges the local order when he uncovers the secrets of a convent's workhouse."),
    ("The Piano Lesson", "A family conflict erupts over a prized heirloom piano with significant family history and painful memories of slavery."),
    ("Nickel Boys", "Two African-American boys forge an unbreakable bond while attending a reform school in Jim Crow-era Florida where abuse is rampant."),
    ("Here", "A couple's living room becomes the backdrop of a multigenerational story spanning hundreds of years at the same geographic location."),
    ("Better Man", "A musical biopic following the extraordinary rise and fall of pop star Robbie Williams, told through the lens of his own perspective."),
    ("A Complete Unknown", "The early years of Bob Dylan's extraordinary rise from anonymous folk singer to international rock and roll icon in the 1960s New York music scene."),
    ("The Order", "An FBI agent investigating a series of armored car robberies discovers the robberies are linked to a white supremacist group in the Pacific Northwest."),
    ("We Live in Time", "A couple falls in love in stages, interweaving the story of their relationship through multiple timelines as they face life's greatest challenge."),
    ("Elevation", "A single mother living in the mountains is forced to help a mysterious young woman and her son while fighting to protect her own family from creatures that hunt in higher altitudes."),
]


def generate_sample_dataset(output_path: str = "data/imdb_2024_movies.csv"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df = pd.DataFrame(SAMPLE_MOVIES, columns=["movie_name", "storyline"])
    df.to_csv(output_path, index=False)
    print(f"[INFO] Sample dataset with {len(df)} movies saved to '{output_path}'")


if __name__ == "__main__":
    generate_sample_dataset()
