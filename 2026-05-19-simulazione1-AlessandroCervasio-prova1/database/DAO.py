from database.DB_connect import DBConnect
from model.artist import Artist
from model.customer import Customer
from model.genre import Genre
from model.playlist import Playlist


class DAO():
    # metodo per ottenere da db tutti i generi musicali
    @staticmethod
    def getAllGenres():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select g.*
                       from genre g 
                                               """

        cursor.execute(query)

        for row in cursor:
            result.append(Genre(**row))

        cursor.close()
        conn.close()
        return result


    @staticmethod
    def getAllArtists():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select a.*
                    from artist a """

        cursor.execute(query)

        for row in cursor:
            result.append(Artist(**row))

        cursor.close()
        conn.close()
        return result

    # metodo per ottenere da db tutti gli artisti con almeno un brano del genere selezionato
    @staticmethod
    def getAllArtistsWithGenre(genreId):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """with tabella1 as (
                    select distinct  a.ArtistId as ArtistiId
                    from track t 
                    join album a on a.AlbumId =t.AlbumId 
                    where t.GenreId = %s
                    )
                    select a.*
                    from artist a , tabella1 
                    where a.ArtistId = tabella1.ArtistiId """

        cursor.execute(query, (genreId, ))

        for row in cursor:
            result.append(Artist(**row))

        cursor.close()
        conn.close()
        return result

    # coppie di artisti per cui esiste almeno un cliente che ha acquistato i brani di entrambi
    # selezionati già sulla base del genere

    @staticmethod
    def getCoppieArtistsSameCustomerWithGenre(genreId):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """with tabella1 as(
                    select distinct i2.TrackId tid, i.CustomerId cid
                    from invoice i 
                    join invoiceline i2 on i.InvoiceId =i2.InvoiceId 
                    ),
                    tabella2 as (
                    select distinct t.TrackId tid, a.ArtistId aid 
                    from track t 
                    join album a on a.AlbumId = t.AlbumId
                    where t.GenreId = %s
                    ),
                    tabella3 as(
                    select distinct t1.cid, t2.aid
                    from tabella1 t1, tabella2 t2
                    where t1.tid=t2.tid
                    )
                    select distinct ta.aid a1, tb.aid a2
                    from tabella3 ta, tabella3 tb
                    where ta.aid < tb.aid 
                    and ta.cid = tb.cid"""

        cursor.execute(query, (genreId,))

        for row in cursor:
            result.append((row["a1"], row["a2"]))

        cursor.close()
        conn.close()
        return result

    #calcolo della popolarità di un artista sulla base delle tracce totali vendute di quel genere
    @staticmethod
    def getPopolaritaArtistId(artistiId, genreId):
        conn = DBConnect.get_connection()

        result = 0

        cursor = conn.cursor(dictionary=True)
        query = """with tabella1 as(
                    select distinct t.TrackId tid
                    from track t, album a 
                    where t.AlbumId =a.AlbumId 
                    and ArtistId = %s
                    and t.GenreId =%s
                    )
                    select SUM(i.Quantity ) as popolarita
                    from invoiceline i 
                    join tabella1 on i.TrackId = tabella1.tid"""

        cursor.execute(query, (artistiId,genreId))

        for row in cursor:
            result=int(row["popolarita"])

        cursor.close()
        conn.close()
        return result


    # 1) TRACCE SIMILI A PROVE D'ESAME

    # ottenimento di tutti i distinct paesi di provenienza dai customer
    @staticmethod
    def getAllCountries(): #from CUSTOMERS
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select distinct c.Country as country
                    from customer c 
                    order by c.Country
                        """

        cursor.execute(query)

        for row in cursor:
            result.append(row["country"])

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getAllCustomers():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select distinct c.*
                from customer c 
                            """

        cursor.execute(query)

        for row in cursor:
            result.append(Customer(**row))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getCustomerOnCountryAndGenre(country, genreId):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """with tabella1 as (
                    select c.customerId, i.InvoiceId 
                    from customer c 
                    join invoice i on c.CustomerId = i.CustomerId 
                    where c.Country =%s
                    ), 
                    tabella2 as (
                    select i.InvoiceId 
                    from invoiceline i
                    join track t on t.TrackId = i.TrackId 
                    and t.GenreId = %s
                    )
                    select distinct t1.customerid as cid
                    from tabella1 t1, tabella2 t2
                    where t1.invoiceid = t2.invoiceid  """

        cursor.execute(query, (country, genreId))

        for row in cursor:
            result.append(row["cid"])

        cursor.close()
        conn.close()
        return result

    # Archi costituiti dai clienti che hanno acquistato almeno un brano dello stesso artista appartenente al genere
    @staticmethod
    def getCoppieCustomerCounrySameArtistGnere(country, genreId):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """with tabella0 as (
                    select distinct c.CustomerId 
                    from customer c 
                    where c.Country =%s
                    ),
                    tabella1 as (
                    select a.ArtistId , t.TrackId 
                    from track t
                    join album a on a.AlbumId = t.AlbumId 
                    where t.GenreId =%s
                    ),
                    tabella2 as (
                    select i.CustomerId, i2.TrackId 
                    from invoice i, invoiceline i2, tabella0
                    where i.InvoiceId = i2.InvoiceId 
                    and i.CustomerId = tabella0.customerid 
                    ),
                    tabella3 as (
                    select distinct tabella1.artistid as aid, tabella2.customerid as cid
                    from tabella1 
                    join tabella2 on tabella1.trackid = tabella2.trackid
                    )
                    select ta.cid aid, tb.cid bid, COUNT(ta.aid) as peso
                    from tabella3 ta, tabella3 tb
                    where ta.cid < tb.cid 
                    and ta.aid = tb.aid
                    group by ta.cid, tb.cid  """

        cursor.execute(query, (country, genreId))

        for row in cursor:
            result.append((row["aid"], row["bid"], row["peso"]))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getTotalSpesaForCustomerAndGenre(genreId, customerId):
        conn = DBConnect.get_connection()


        cursor = conn.cursor(dictionary=True)
        query = """with tabella1 as (
                    select distinct i.InvoiceId 
                    from track t 
                    join invoiceline i on i.TrackId =t.TrackId 
                    where t.GenreId = %s
                    )
                    select sum(i.total) as spesaTot
                    from invoice i 
                    join tabella1 on tabella1.invoiceid = i.InvoiceId 
                    where i.CustomerId = %s """

        cursor.execute(query, (genreId,customerId ))

        for row in cursor:
            result=row["spesaTot"]

        cursor.close()
        conn.close()
        return result


    # 2)

    # nodi pari alle playlist che condividono il genere e almeno un brano di durata superiore al valore in millisecondi
    @staticmethod
    def getPlaylistGenreDuration(genreId, durationMilliseconds):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """with tabella1 as (
                    select t.*
                    from track t 
                    where t.GenreId =%s
                    and t.Milliseconds >= %s
                    ), 
                    tabella2 as (
                    select distinct p.PlaylistId 
                    from playlisttrack p 
                    join tabella1 on p.TrackId  = tabella1.TrackId
                    )
                    select p.*
                    from playlist p 
                    join tabella2 on p.PlaylistId = tabella2.playlistid """

        cursor.execute(query, (genreId, durationMilliseconds))

        for row in cursor:
            result.append(Playlist(**row))

        cursor.close()
        conn.close()
        return result

    #archi: playlist che condividono almeno un brano valido, peso pari al numero di brani condivisi
    @staticmethod
    def getCoppiePlaylistConAlmenoUnoStessoBranoValido(genreId, durationMilliseconds):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """with tabella1 as (
                    select t.*
                    from track t 
                    where t.GenreId =%s
                    and t.Milliseconds >= %s
                    ),
                    tabella2 as (
                    select distinct p.PlaylistId , tabella1.TrackId 
                    from playlisttrack p 
                    join tabella1 on p.TrackId  = tabella1.TrackId
                    )
                    select ta.playlistid aid , tb.playlistid bid, count(ta.trackid ) as weight
                    from tabella2 ta, tabella2 tb
                    where ta.trackid = tb.trackid 
                    and ta.playlistid  < tb.playlistid
                    group by ta.playlistid , tb.playlistid  """

        cursor.execute(query, (genreId, durationMilliseconds))

        for row in cursor:
            result.append((row["aid"], row["bid"], row["weight"]))

        cursor.close()
        conn.close()
        return result

    # direzione degli archi data dalla playlist con il maggior numero di brani:
    #calcolatore numero brani di una playlist

    @staticmethod
    def getNumeroBraniPlaylist(playlistId):
        conn = DBConnect.get_connection()

        cursor = conn.cursor(dictionary=True)
        query = """select count(distinct p.TrackId ) as numero_brani
                    from playlisttrack p 
                    where p.PlaylistId  = %s """

        cursor.execute(query, (playlistId, ))

        for row in cursor:
            result= row["numero_brani"]

        cursor.close()
        conn.close()
        return result

    # tutte le playlist salvate
    @staticmethod
    def getAllPlaylists():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select p.*
                    from playlist p 
                                               """

        cursor.execute(query)

        for row in cursor:
            result.append(Playlist(**row))

        cursor.close()
        conn.close()
        return result


    # 3)

    @staticmethod
    def getAllYearsInvoice():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select distinct (year(i.InvoiceDate)) as anno
                    from invoice i 
                    order by anno  """

        cursor.execute(query)

        for row in cursor:
            result.append(row["anno"])

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getBillingCountryOnGenreAndYear(genreId, year):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """with tabella1 as (
                    select i.*
                    from track t 
                    join invoiceline i on i.TrackId = t.TrackId 
                    where t.GenreId = %s
                    )
                    select distinct i.BillingCountry as billingCountry 
                    from invoice i 
                    join tabella1 on tabella1.InvoiceId = i.InvoiceId
                    where year(i.InvoiceDate)= %s  """

        cursor.execute(query, (genreId, year))

        for row in cursor:
            result.append(row["billingCountry"])

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getCoppieBillingCountries(genreId, year):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """with tabella1 as (
                    select t.*
                    from track t 
                    where t.GenreId = %s
                    ), 
                    tabella2 as (
                    select distinct tabella1.AlbumId as albumId, i.InvoiceId as iid
                    from tabella1 
                    join invoiceline i on i.TrackId = tabella1.TrackId
                    ),
                    tabella3 as (
                    select tabella2.albumid as albumId, tabella2.iid , i.BillingCountry as country 
                    from invoice i 
                    join tabella2 on i.InvoiceId = tabella2.iid
                    and year(i.InvoiceDate )= %s
                    )
                    select distinct ta.country as ca, tb.country as cb
                    from tabella3 ta, tabella3 tb
                    where ta.albumid = tb.albumid 
                    and ta.country < tb.country"""

        cursor.execute(query, (genreId, year))

        for row in cursor:
            result.append((row["ca"], row["cb"]))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getSpesaTotaleInBillingCountry(genreId, year, country):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """with tabella1 as (
                    select i.*
                    from track t 
                    join invoiceline i on i.TrackId = t.TrackId 
                    where t.GenreId = %s
                    )
                    select sum(i.Total ) as spesa_totale
                    from invoice i 
                    join tabella1 on tabella1.InvoiceId = i.InvoiceId
                    where year(i.InvoiceDate)= %s
                    and i.BillingCountry =%s
                      """

        cursor.execute(query, (genreId, year, country))

        for row in cursor:
            result=row["spesa_totale"]

        cursor.close()
        conn.close()
        return result


