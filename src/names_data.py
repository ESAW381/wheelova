# Name lists for /random-name-generator.
# Girl/boy/baby names: names that have ranked high in US Social Security Administration baby-name data (public domain).
# Last names: common surnames from the US Census Bureau surname list (public domain).
# Merged with the site's original illustrative list, which adds widely used South Asian, Middle Eastern and East Asian names.
from data import NAMES as _OLD
_GIRL = """Mary Patricia Jennifer Linda Elizabeth Barbara Susan Jessica Sarah Karen Lisa Nancy Betty Margaret Sandra Ashley Kimberly Emily Donna Michelle
Carol Amanda Dorothy Melissa Deborah Stephanie Rebecca Sharon Laura Cynthia Kathleen Amy Angela Shirley Anna Brenda Pamela Emma Nicole Helen
Samantha Katherine Christine Debra Rachel Carolyn Janet Catherine Maria Heather Diane Ruth Julie Olivia Joyce Virginia Victoria Kelly Lauren Christina
Joan Evelyn Judith Megan Andrea Cheryl Hannah Jacqueline Martha Gloria Teresa Ann Sara Madison Frances Kathryn Janice Jean Abigail Alice Julia
Judy Sophia Grace Denise Amber Doris Marilyn Danielle Beverly Isabella Theresa Diana Natalie Brittany Charlotte Marie Kayla Alexis Lori Ava
Mia Amelia Harper Evelyn Abigail Ella Avery Scarlett Aria Chloe Camila Penelope Riley Layla Lillian Nora Zoey Mila Aubrey Hazel
Violet Aurora Savannah Audrey Brooklyn Bella Claire Skylar Lucy Paisley Everly Caroline Nova Genesis Emilia Kennedy Maya Willow Kinsley Naomi
Aaliyah Elena Ariana Allison Gabriella Alice Madelyn Cora Ruby Eva Serenity Autumn Adeline Hailey Gianna Valentina Isla Eliana Quinn Nevaeh
Ivy Sadie Piper Lydia Alexa Josephine Emery Delilah Arianna Vivian Kaylee Sophie Brielle Madeline Peyton Rylee Clara Hadley Melanie Mackenzie
Reagan Adalynn Liliana Aubree Jade Katherine Isabelle Natalia Raelynn Maria Athena Ximena Arya Leilani Taylor Faith Rose Kylie Alexandra Mary
Margaret Lyla Ashley Amaya Eliza Brianna Bailey Andrea Khloe Jasmine Melody Iris Isabel Norah Annabelle Valeria Emerson Adalyn Ryleigh Eden
Emersyn Anastasia Kayla Alyssa Juliana Charlie Esther Ariel Cecilia Valerie Alina Molly Reese Aliyah Lilly Parker Finley Morgan Sydney Jordyn
Eloise Trinity Daisy Kimberly Lauren Genevieve Sara Arabella Harmony Elise Remi Teagan Alexis London Sloane Laila Lucia Diana Juliette Sienna
Elliana Londyn Ayla Callie Gracie Josie Amara Jocelyn Daniela Everleigh Mya Rachel Summer Alana Brooke Alaina Mckenzie Catherine Amy Presley
Journee Rosalie Ember Brynlee Rowan Joanna Paige Rebecca Ana Sawyer Mariah Nicole Brooklynn Payton Marley Fiona Georgia Lila Harley Adelyn
Alivia Noelle Gemma Vanessa Journey Makayla Angelina Adaline Catalina Alayna Julianna Leila Lola Adriana June Juliet Jayla River Tessa Lia
Dakota Delaney Selena Blakely Ada Camille Zara Malia Hope Samantha Ainsley Hayden Wren Margot Freya Luna Stella Hazel Sofia""".split()
_BOY = """James Robert John Michael David William Richard Joseph Thomas Christopher Charles Daniel Matthew Anthony Mark Donald Steven Andrew Paul Joshua
Kenneth Kevin Brian George Timothy Ronald Jason Edward Jeffrey Ryan Jacob Gary Nicholas Eric Jonathan Stephen Larry Justin Scott Brandon
Benjamin Samuel Gregory Alexander Patrick Frank Raymond Jack Dennis Jerry Tyler Aaron Jose Adam Nathan Henry Zachary Douglas Peter Kyle
Noah Ethan Jeremy Walter Christian Keith Roger Terry Austin Sean Gerald Carl Harold Dylan Arthur Lawrence Jordan Jesse Bryan Billy
Bruce Gabriel Joe Logan Alan Juan Albert Willie Elijah Wayne Randy Vincent Mason Roy Ralph Bobby Russell Bradley Philip Eugene
Liam Oliver Lucas Levi Mateo Ezra Luca Asher Leo Jackson Sebastian Aiden Owen Theodore Hudson Grayson Wyatt Julian Josiah Isaac
Lincoln Jaxon Carter Luke Anthony Dylan Maverick Kai Hunter Isaiah Thomas Charles Caleb Josiah Christopher Ezekiel Miles Jaxson Nolan Cameron
Waylon Easton Adrian Colton Landon Jeremiah Angel Roman Greyson Santiago Ian Eli Jace Jameson Everett Axel Robert Brooks Silas Bennett
Cooper Leonardo Parker Declan Weston Carson Ryder Rowan Beau Emmett Micah Xavier Jonah Kayden Vincent Bryson Legend Damian George Harrison
Diego Giovanni Max Zion Milo Atlas Kingston Jasper Sawyer Luka Archer Kaiden Wesley Tristan Malachi Brody Elias Amir Graham Emiliano
Rhett Calvin Myles Abel Ryker Knox Zayden Jude Gael Bentley Finn Hayden Antonio Alex Arlo Brantley Tucker Enzo Ivan Juan
Caden Jesus Theo Victor Justin Kaleb Lorenzo Maddox Adam Dean Barrett Judah Bodhi Oscar Nathaniel Kevin Alan Jayce Chase Felix
Grant Zane Matteo Omar Jaden Steven Colt Andres Tobias Cole Rafael Jesse Karter Kyrie Nicolas Thiago Ayden Elliot Paxton Hendrix
Kenneth Blake Messiah Riley Jett Gideon Griffin Callum August Dawson Peter Maximus Beckett Ellis Atticus Xander Preston Brandon Kyle Luis
Charlie Edward Lukas Javier Knox Cohen Holden Prince Hugo Remington Phoenix Wade Derek Reid Rory Spencer Shane Travis Trevor Wells""".split()
_BABY_GIRL = """Olivia Emma Charlotte Amelia Sophia Mia Isabella Ava Evelyn Luna Harper Sofia Camila Eleanor Elizabeth Violet Scarlett Emily Hazel Lily
Gianna Aurora Penelope Aria Nora Chloe Ellie Mila Avery Layla Abigail Ella Isla Eliana Nova Madison Zoe Ivy Grace Lucy
Willow Emilia Riley Naomi Victoria Stella Elena Hannah Valentina Maya Zoey Delilah Leah Lainey Lillian Paisley Genesis Madelyn Sadie Sophie
Leilani Addison Natalie Josephine Alice Ruby Claire Kinsley Everly Emery Adeline Kennedy Maeve Audrey Autumn Athena Eden Iris Anna Eloise
Jade Maria Caroline Brooklyn Quinn Aaliyah Vivian Liliana Gabriella Hailey Sarah Savannah Cora Madeline Natalia Ariana Lydia Lyla Clara Allison""".split()
_BABY_BOY = """Liam Noah Oliver James Elijah Mateo Theodore Henry Lucas William Benjamin Levi Sebastian Jack Ezra Michael Daniel Leo Owen Samuel
Hudson Alexander Asher Luca Ethan John David Jackson Joseph Mason Luke Matthew Julian Dylan Elias Jacob Maverick Gabriel Logan Aiden
Thomas Isaac Miles Grayson Santiago Anthony Wyatt Carter Jayden Ezekiel Caleb Cooper Josiah Charles Christopher Isaiah Nolan Cameron Nathan Joshua
Kai Waylon Angel Lincoln Andrew Roman Adrian Aaron Wesley Ian Thiago Axel Brooks Bennett Weston Rowan Christian Theo Beau Eli
Silas Jonathan Ryan Leonardo Walker Jaxon Micah Everett Robert Enzo Parker Jeremiah Jose Colton Luka Easton Landon Jordan Amir Gael""".split()
_LAST = """Smith Johnson Williams Brown Jones Garcia Miller Davis Rodriguez Martinez Hernandez Lopez Gonzalez Wilson Anderson Thomas Taylor Moore Jackson Martin
Lee Perez Thompson White Harris Sanchez Clark Ramirez Lewis Robinson Walker Young Allen King Wright Scott Torres Nguyen Hill Flores
Green Adams Nelson Baker Hall Rivera Campbell Mitchell Carter Roberts Gomez Phillips Evans Turner Diaz Parker Cruz Edwards Collins Reyes
Stewart Morris Morales Murphy Cook Rogers Gutierrez Ortiz Morgan Cooper Peterson Bailey Reed Kelly Howard Ramos Kim Cox Ward Richardson
Watson Brooks Chavez Wood James Bennett Gray Mendoza Ruiz Hughes Price Alvarez Castillo Sanders Patel Myers Long Ross Foster Jimenez
Powell Jenkins Perry Russell Sullivan Bell Coleman Butler Henderson Barnes Gonzales Fisher Vasquez Simmons Romero Jordan Patterson Alexander Hamilton Graham
Reynolds Griffin Wallace Moreno West Cole Hayes Bryant Herrera Gibson Ellis Tran Medina Aguilar Stevens Murray Ford Castro Marshall Owens
Harrison Fernandez Mcdonald Woods Washington Kennedy Wells Vargas Henry Chen Freeman Webb Tucker Guzman Burns Crawford Olson Simpson Porter Hunter
Gordon Mendez Silva Shaw Snyder Mason Dixon Munoz Hunt Hicks Holmes Palmer Wagner Black Robertson Boyd Rose Stone Salazar Fox
Warren Mills Meyer Rice Schmidt Garza Daniels Ferguson Nichols Stephens Soto Weaver Ryan Gardner Payne Grant Dunn Kelley Spencer Hawkins
Arnold Pierce Vazquez Hansen Peters Santos Hart Bradley Knight Elliott Cunningham Duncan Armstrong Hudson Carroll Lane Riley Andrews Alvarado Ray
Delgado Berry Perkins Hoffman Johnston Matthews Pena Richards Contreras Willis Carpenter Lawrence Sandoval Guerrero George Chapman Rios Estrada Ortega Watkins""".split()
def _u(*ls):
    out, seen = [], set()
    for l in ls:
        for n in l:
            if n not in seen: seen.add(n); out.append(n)
    return out
GIRL = _u(_GIRL, _OLD["female"])
BOY = _u(_BOY, _OLD["male"])
LAST = _u(_LAST, _OLD["last"])
BABY_GIRL = _u(_BABY_GIRL); BABY_BOY = _u(_BABY_BOY)
NAMES2 = {"female": GIRL, "male": BOY, "last": LAST, "babyf": BABY_GIRL, "babym": BABY_BOY}
