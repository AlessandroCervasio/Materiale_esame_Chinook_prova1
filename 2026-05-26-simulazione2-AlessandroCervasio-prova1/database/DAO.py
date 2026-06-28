from database.DB_connect import DBConnect
from model.director_mapping import DirectorMapping
from model.genre import Genre
from model.movie import Movie
from model.name import Name


class DAO():
    @staticmethod
    def getAllDDRatings():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select distinct r.avg_rating AS rate
                    from ratings r 
                    order by r.avg_rating  """

        cursor.execute(query)

        for row in cursor:
            result.append(row["rate"])

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getActorsWithRangeOfRatings(rate1, rate2):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """with tabella1 as (
                    select m.id as mid
                    from movie m 
                    join ratings r  on m.id = r.movie_id 
                    and r.avg_rating >= %s
                    and r.avg_rating <= %s
                    ),
                    tabella2 as (
                    select rm.name_id as nid
                    from role_mapping rm 
                    join tabella1 on tabella1.mid=rm.movie_id 
                    where rm.category = "actor" or rm.category ="actress"
                    )
                    select n.*
                    from names n 
                    join tabella2 on n.id= tabella2.nid
                    where n.date_of_birth is not null """

        cursor.execute(query, (rate1, rate2))

        for row in cursor:
            result.append(Name(**row))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getAllNames():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select distinct n.*
                    from names n  """

        cursor.execute(query)

        for row in cursor:
            result.append(Name(**row))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getActorsHannoRecitatoAssiemeWithRatings(rate1, rate2):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """with tabella1 as (
                    select rm.*
                    from role_mapping rm 
                    where rm.category ="actor" or rm.category ="actress"
                    ),
                    tabella2 as (
                    select ta.name_id aid, tb.name_id bid, ta.movie_id as mid
                    from tabella1 ta, tabella1 tb
                    where ta.movie_id = tb.movie_id
                    and ta.name_id < tb.name_id 
                    ), 
                    tabella3 as (
                    select distinct m.*
                    from movie m
                    join ratings r on m.id=r.movie_id 
                    where r.avg_rating >=%s
                    and r.avg_rating <= %s
                    and m.worlwide_gross_income is not NULL
                    )
                    select tabella2.aid as aid, tabella2.bid as bid, sum(cast(trim(replace(t3.worlwide_gross_income, '$', '')) as unsigned)) as income
                    from tabella3 t3 
                    join tabella2 on tabella2.mid= t3.id 
                    group by aid, bid"""

        cursor.execute(query, (rate1, rate2))

        for row in cursor:
            result.append((row["aid"], row["bid"], row["income"]))

        cursor.close()
        conn.close()
        return result

    # PROVE SIMILI AGLI ESAMI DEGLI ANNI PASSATI

    # 1)

    @staticmethod
    def getAllGenres():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select distinct g.genre
                    from genre g """

        cursor.execute(query)

        for row in cursor:
            result.append(row["genre"])

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getAllMovies():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select distinct m.*
                    from movie m  """

        cursor.execute(query)

        for row in cursor:
            result.append(Movie(**row))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getAllMoviesYears():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select distinct m.`year` as year 
                    from movie m"""

        cursor.execute(query)

        for row in cursor:
            result.append(row["year"])

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getMoviesGenreYearRange(genre, min_year, max_year):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """with tabella1 as (
                    select g.movie_id 
                    from genre g 
                    where g.genre = %s
                    )
                    select distinct m.*
                    from movie m 
                    join tabella1 on m.id = tabella1.movie_id
                    where m.year>=%s
                    and m.year <=%s"""

        cursor.execute(query, (genre, min_year, max_year))

        for row in cursor:
            result.append(Movie(**row))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getCoppieFilmConAttoriInComune(genre, min_year, max_year):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """with tabella1 as (
                select g.movie_id 
                from genre g 
                where g.genre = %s
                ),
                tabella2 as (
                select distinct m.id
                from movie m 
                join tabella1 on m.id = tabella1.movie_id
                where m.year>=%s
                and m.year <=%s
                ),
                tabella3 as (
                select distinct rm.movie_id, rm.name_id 
                from tabella2 , role_mapping rm 
                where tabella2.id = rm.movie_id
                and (rm.category = "actor" or rm.category ="actress")
                )
                select ta.movie_id aid, tb.movie_id bid, count(ta.name_id ) as numero
                from tabella3 ta, tabella3 tb
                where ta.movie_id < tb.movie_id 
                and ta.name_id = tb.name_id 
                group by ta.movie_id , tb.movie_id"""

        cursor.execute(query, (genre, min_year, max_year))

        for row in cursor:
            result.append((row["aid"], row["bid"], row["numero"]))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getRatingDelMovie(movieId):
        conn = DBConnect.get_connection()



        cursor = conn.cursor(dictionary=True)
        query = """select r.avg_rating rating, r.total_votes as tot_votes
            from ratings r 
            where r.movie_id = %s"""

        cursor.execute(query, (movieId,))

        for row in cursor:
            result=(row["rating"], row["tot_votes"])

        cursor.close()
        conn.close()
        return result


    #duration movie
    @staticmethod
    def getMovieDuration(movieId):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select m.duration 
                    from movie m 
                    where m.id = %s"""

        cursor.execute(query, (movieId,))

        for row in cursor:
            result.append(row["duration"])

        cursor.close()
        conn.close()
        return result


    # 2)

    @staticmethod
    def getAllMoviesCountries():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select distinct m.country as country
                    from movie m
                     where m.country is not null
                     order by m.country asc"""

        cursor.execute(query)

        for row in cursor:
            result.append(row["country"])

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getAllDirectors():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select distinct dm.*
                    from director_mapping dm  """

        cursor.execute(query)

        for row in cursor:
            result.append(DirectorMapping(**row))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getDirectorsWithMovieCountryAndTotalVotes(movie_country, vMin):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """with tabella1 as(
                    select m.id as mid
                    from movie m 
                    join ratings r on m.id = r.movie_id 
                    where m.country = %s
                    and r.total_votes >= %s
                    )
                    select distinct dm.*
                    from director_mapping dm 
                    join tabella1 on dm.movie_id = tabella1.mid

                        """

        cursor.execute(query, (movie_country, vMin))

        for row in cursor:
            result.append(DirectorMapping(**row))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getCoppieDirectorsSameGenre(movie_country, vMin):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """with tabella1 as(
                    select m.id as mid, r.total_votes as votes
                    from movie m 
                    join ratings r on m.id = r.movie_id 
                    where m.country = %s
                    and r.total_votes >= %s
                    ),
                    tabella2 as (
                    select g.genre as gid, tabella1.mid as mid, tabella1.votes as votes
                    from tabella1 
                    join genre g on tabella1.mid = g.movie_id 
                    ),
                    tabella3 as(
                    select dm.name_id as nid, tabella2.gid, sum(tabella2.votes) as votes
                    from director_mapping dm 
                    join tabella2 on dm.movie_id = tabella2.mid
                    group by nid, gid
                    )
                    select ta.nid as aid, tb.nid as bid, sum(ta.votes+tb.votes)as weight
                    from tabella3 ta, tabella3 tb
                    where ta.nid < tb.nid
                    and ta.gid= tb.gid
                    group by aid, bid

                    """

        cursor.execute(query, (movie_country, vMin))

        for row in cursor:
            result.append((row["aid"], row["bid"], row["weight"]))

        cursor.close()
        conn.close()
        return result
