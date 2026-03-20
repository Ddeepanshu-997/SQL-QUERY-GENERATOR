import sqlite3
import os

DB_NAME = "chatbot.db"

def create_database():
    # Remove old DB if exists (optional – clean rebuild)
    if os.path.exists(DB_NAME):
        os.remove(DB_NAME)

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    print("📦 Creating table...")

    # Create table (SQLite compatible)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS my_table (
        id INTEGER PRIMARY KEY,
        first_name TEXT,
        last_name TEXT,
        email TEXT,
        gender TEXT,
        ip_address TEXT
    )
    """)

    print("📥 Inserting data...")

    # ==============================
    # 🔴 PASTE ALL YOUR INSERT STATEMENTS BELOW
    # (Do NOT include CREATE TABLE)
    # ==============================

    sql_script = """ INSERT INTO my_table (id, first_name, last_name, email, gender, ip_address)
    VALUES
    (1, 'Winifield', 'Semonin', 'wsemonin0@dion.ne.jp', 'Male', '99.194.69.17'),
    (2, 'Bobette', 'Blackie', 'bblackie1@redcross.org', 'Female', '237.123.41.206'),
    (3, 'Diane-marie', 'Sikorski', 'dsikorski2@un.org', 'Female', '208.87.218.230'),
    (4, 'Harmonia', 'Budgey', 'hbudgey3@artisteer.com', 'Female', '135.78.168.147'),
    (5, 'Andriette', 'Challis', 'achallis4@usatoday.com', 'Female', '176.156.172.8'),
    (6, 'Gabriel', 'Isenor', 'gisenor5@furl.net', 'Male', '203.106.239.111'),
    (7, 'Moshe', 'Antrum', 'mantrum6@altervista.org', 'Polygender', '174.62.245.180'),
    (8, 'Darnell', 'Cassimer', 'dcassimer7@cloudflare.com', 'Agender', '228.146.187.222'),
    (9, 'Eric', 'Beetles', 'ebeetles8@ted.com', 'Male', '160.112.190.24'),
    (10, 'Otes', 'Stillwell', 'ostillwell9@omniture.com', 'Male', '217.237.79.21'),
    (11, 'Dorolice', 'Janauschek', 'djanauscheka@spiegel.de', 'Female', '145.105.179.80'),
    (12, 'Dill', 'Grolmann', 'dgrolmannb@vinaora.com', 'Male', '23.143.64.240'),
    (13, 'Vasily', 'Mangeot', 'vmangeotc@umn.edu', 'Agender', '4.49.196.142'),
    (14, 'Allix', 'Roycroft', 'aroycroftd@sohu.com', 'Female', '202.150.226.43'),
    (15, 'Fayina', 'Scrammage', 'fscrammagee@shinystat.com', 'Bigender', '155.115.165.162'),
    (16, 'Phillie', 'Maysor', 'pmaysorf@cbsnews.com', 'Female', '207.100.137.21'),
    (17, 'Janette', 'Bracknell', 'jbracknellg@mtv.com', 'Genderfluid', '60.126.246.17'),
    (18, 'Monroe', 'Carlett', 'mcarletth@cafepress.com', 'Male', '163.61.148.45'),
    (19, 'Forster', 'Wisedale', 'fwisedalei@state.tx.us', 'Male', '229.37.122.196'),
    (20, 'Jayme', 'Fullbrook', 'jfullbrookj@biglobe.ne.jp', 'Male', '194.110.105.210'),
    (21, 'Sharline', 'Seviour', 'sseviourk@alexa.com', 'Female', '131.30.49.76'),
    (22, 'Mariska', 'Dives', 'mdivesl@eventbrite.com', 'Female', '67.31.31.191'),
    (23, 'Marlene', 'Gajewski', 'mgajewskim@reddit.com', 'Female', '204.18.121.135'),
    (24, 'Jude', 'Pearch', 'jpearchn@howstuffworks.com', 'Male', '199.194.206.142'),
    (25, 'Desmund', 'Grimestone', 'dgrimestoneo@cnn.com', 'Male', '199.110.168.255'),
    (26, 'Rafaelia', 'Cobby', 'rcobbyp@umn.edu', 'Female', '117.98.106.6'),
    (27, 'Ella', 'Woolley', 'ewoolleyq@dailymotion.com', 'Female', '25.128.218.218'),
    (28, 'Park', 'Casol', 'pcasolr@pbs.org', 'Male', '88.12.215.162'),
    (29, 'Gilli', 'Carverhill', 'gcarverhills@hao123.com', 'Female', '8.168.127.71'),
    (30, 'Niccolo', 'Hammett', 'nhammettt@yelp.com', 'Male', '226.158.57.111'),
    (31, 'Pace', 'Dundendale', 'pdundendaleu@wisc.edu', 'Male', '109.241.218.37'),
    (32, 'Pepillo', 'Barlthrop', 'pbarlthropv@ycombinator.com', 'Male', '246.255.214.137'),
    (33, 'Homer', 'Hadwen', 'hhadwenw@people.com.cn', 'Male', '48.17.61.89'),
    (34, 'Flemming', 'Rochford', 'frochfordx@nationalgeographic.com', 'Male', '174.35.164.236'),
    (35, 'Bronny', 'Massimi', 'bmassimiy@usa.gov', 'Male', '99.87.73.122'),
    (36, 'Amerigo', 'Marjanovic', 'amarjanovicz@samsung.com', 'Male', '149.208.233.210'),
    (37, 'Justino', 'Basilotta', 'jbasilotta10@histats.com', 'Male', '79.64.90.98'),
    (38, 'Calli', 'Coils', 'ccoils11@comsenz.com', 'Female', '1.190.55.113'),
    (39, 'Dinah', 'Fratczak', 'dfratczak12@edublogs.org', 'Female', '122.46.138.199'),
    (40, 'Demeter', 'Shankster', 'dshankster13@bandcamp.com', 'Non-binary', '125.26.170.143'),
    (41, 'Fenelia', 'Gaskill', 'fgaskill14@dot.gov', 'Female', '15.33.77.22'),
    (42, 'Mil', 'Matveiko', 'mmatveiko15@pen.io', 'Female', '82.96.11.143'),
    (43, 'Damara', 'Emons', 'demons16@1688.com', 'Genderfluid', '118.15.249.66'),
    (44, 'Randy', 'Cutmore', 'rcutmore17@joomla.org', 'Female', '186.159.111.255'),
    (45, 'Penn', 'Bettenay', 'pbettenay18@cbslocal.com', 'Male', '13.21.48.148'),
    (46, 'Duky', 'Arboine', 'darboine19@amazonaws.com', 'Male', '109.57.69.113'),
    (47, 'Jeanna', 'Askey', 'jaskey1a@sphinn.com', 'Female', '101.22.107.17'),
    (48, 'Willey', 'Mitchelhill', 'wmitchelhill1b@mit.edu', 'Male', '135.173.19.84'),
    (49, 'Udale', 'Decruse', 'udecruse1c@nbcnews.com', 'Male', '119.98.158.71'),
    (50, 'Jacques', 'Meugens', 'jmeugens1d@fotki.com', 'Male', '77.32.219.10'),
    (51, 'Archer', 'Udy', 'audy1e@wp.com', 'Male', '21.141.241.55'),
    (52, 'Vladimir', 'Eliyahu', 'veliyahu1f@nbcnews.com', 'Male', '54.31.169.244'),
    (53, 'Faina', 'Sheers', 'fsheers1g@seattletimes.com', 'Female', '64.190.118.0'),
    (54, 'Annamarie', 'Ruthen', 'aruthen1h@a8.net', 'Female', '11.162.138.253'),
    (55, 'Jule', 'Surmeyer', 'jsurmeyer1i@flavors.me', 'Male', '142.137.59.91'),
    (56, 'Richy', 'Huffadine', 'rhuffadine1j@discuz.net', 'Male', '1.10.226.151'),
    (57, 'Angelia', 'Cormode', 'acormode1k@foxnews.com', 'Female', '144.136.101.118'),
    (58, 'Pearl', 'Craighall', 'pcraighall1l@webmd.com', 'Female', '66.96.128.33'),
    (59, 'Duncan', 'Charette', 'dcharette1m@uiuc.edu', 'Male', '6.210.131.23'),
    (60, 'Yelena', 'Lorence', 'ylorence1n@irs.gov', 'Female', '253.150.48.89'),
    (61, 'Skippy', 'Vasilik', 'svasilik1o@yahoo.com', 'Male', '88.205.237.223'),
    (62, 'Isobel', 'Stanistreet', 'istanistreet1p@163.com', 'Female', '76.71.80.18'),
    (63, 'Shea', 'Vanacci', 'svanacci1q@vkontakte.ru', 'Female', '210.75.52.223'),
    (64, 'Willabella', 'MacKowle', 'wmackowle1r@mapquest.com', 'Female', '216.92.230.146'),
    (65, 'Elfrida', 'Novotna', 'enovotna1s@accuweather.com', 'Agender', '186.244.152.112'),
    (66, 'Drusilla', 'Coveley', 'dcoveley1t@so-net.ne.jp', 'Female', '87.242.243.117'),
    (67, 'Giselle', 'Gower', 'ggower1u@fc2.com', 'Female', '127.14.131.215'),
    (68, 'Ann', 'Heelis', 'aheelis1v@mozilla.com', 'Female', '52.20.25.244'),
    (69, 'Laney', 'Mathen', 'lmathen1w@hibu.com', 'Female', '2.35.82.142'),
    (70, 'Nanette', 'Haynes', 'nhaynes1x@ed.gov', 'Female', '121.137.137.82'),
    (71, 'Jud', 'Pietzke', 'jpietzke1y@whitehouse.gov', 'Male', '138.43.79.69'),
    (72, 'Fulvia', 'Hubbold', 'fhubbold1z@blog.com', 'Non-binary', '4.42.150.66'),
    (73, 'Katya', 'Salvidge', 'ksalvidge20@ted.com', 'Female', '255.8.18.39'),
    (74, 'Paige', 'Comer', 'pcomer21@issuu.com', 'Female', '57.131.99.144'),
    (75, 'Sonnie', 'Eland', 'seland22@tiny.cc', 'Male', '85.30.2.15'),
    (76, 'Anastasia', 'Comello', 'acomello23@scientificamerican.com', 'Female', '167.195.86.233'),
    (77, 'Nanny', 'Calltone', 'ncalltone24@ox.ac.uk', 'Female', '13.125.249.160'),
    (78, 'Hogan', 'Gosswell', 'hgosswell25@friendfeed.com', 'Male', '47.9.4.233'),
    (79, 'Teodoro', 'Bims', 'tbims26@sphinn.com', 'Male', '214.59.236.107'),
    (80, 'Allina', 'Jira', 'ajira27@slashdot.org', 'Female', '165.42.94.11'),
    (81, 'Noe', 'Mungin', 'nmungin28@paypal.com', 'Male', '170.11.188.68'),
    (82, 'Trix', 'Grossman', 'tgrossman29@fema.gov', 'Female', '23.199.127.114'),
    (83, 'Cariotta', 'Fullalove', 'cfullalove2a@theglobeandmail.com', 'Female', '9.89.162.179'),
    (84, 'Tammy', 'Cragell', 'tcragell2b@marketwatch.com', 'Male', '53.222.112.164'),
    (85, 'Giustino', 'Privost', 'gprivost2c@oracle.com', 'Male', '67.184.128.1'),
    (86, 'Gwendolin', 'Shwenn', 'gshwenn2d@toplist.cz', 'Female', '209.116.226.44'),
    (87, 'Derrick', 'Danielkiewicz', 'ddanielkiewicz2e@arstechnica.com', 'Non-binary', '202.130.177.127'),
    (88, 'Yankee', 'Inder', 'yinder2f@blogspot.com', 'Male', '74.34.121.221'),
    (89, 'Cindra', 'Davydychev', 'cdavydychev2g@sphinn.com', 'Female', '125.87.160.190'),
    (90, 'Nathalie', 'Reyne', 'nreyne2h@opensource.org', 'Female', '168.102.106.87'),
    (91, 'Woodie', 'McGiff', 'wmcgiff2i@domainmarket.com', 'Male', '153.15.195.28'),
    (92, 'Wini', 'Anespie', 'wanespie2j@blogs.com', 'Female', '96.147.18.22'),
    (93, 'Gerhardt', 'Haug', 'ghaug2k@businessweek.com', 'Male', '180.152.205.213'),
    (94, 'Fianna', 'Yashnov', 'fyashnov2l@kickstarter.com', 'Female', '184.129.255.87'),
    (95, 'Devi', 'Carpenter', 'dcarpenter2m@unicef.org', 'Female', '176.33.211.238'),
    (96, 'Fawne', 'Brimilcombe', 'fbrimilcombe2n@ihg.com', 'Female', '187.249.238.175'),
    (97, 'Rolph', 'Pavy', 'rpavy2o@about.me', 'Male', '193.173.177.125'),
    (98, 'Ruddy', 'Duck', 'rduck2p@opensource.org', 'Polygender', '107.250.17.228'),
    (99, 'Abby', 'Larcier', 'alarcier2q@telegraph.co.uk', 'Male', '240.215.33.95'),
    (100, 'Mona', 'Kohrs', 'mkohrs2r@gizmodo.com', 'Female', '122.192.230.218');
"""

    cursor.executescript(sql_script)

    conn.commit()

    # Verify data count
    cursor.execute("SELECT COUNT(*) FROM my_table")
    count = cursor.fetchone()[0]

    conn.close()

    print(f"✅ Database created successfully!")
    print(f"📊 Total Records Inserted: {count}")


if __name__ == "__main__":
    create_database()
