from sqlalchemy import create_engine, Column, INTEGER, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker
#------------------------- Engine ---------------------------
engine = create_engine("sqlite:///Movies_IMDB.db", echo=False)
engine.connect()
#------------------------- Classes --------------------------
Base = declarative_base()

class MovieInfo(Base):
    __tablename__ = "MovieInfo"
    id = Column(INTEGER, primary_key=True)
    title = Column(String, nullable=False)
    country = Column(String)
    rate = Column(Float)
#---------------------------------------------#
class ActorInfo(Base):
    __tablename__ = "ActorInfo"
    id = Column(INTEGER, primary_key=True)
    fullname = Column(String, nullable=False)
    age = Column(INTEGER)
    awards = Column(String)
#---------------------------------------------#
Base.metadata.create_all(engine)

#------------------------- Session --------------------------
st = sessionmaker(bind=engine)
sessionLocal = st()
#---------------------- Example Data ------------------------
'''
per1 = ActorInfo(fullname="Leonardo DiCaprio",
                   awards="Academy Award, Golden Globe Award", 
                   age=51)
per2 = ActorInfo(fullname="Oscar Isaac",
                   awards="Golden Globe Award, Primetime Emmy Award", 
                    age=47)
sessionLocal.add_all([per1, per2])
sessionLocal.commit()
'''
#___________________________ADD_1_________________________
# obj = MovieInfo(title="Inception", country="usa", rate=9.3)
# sessionLocal.add(obj)
#___________________________ADD_2_________________________
# obj1 = MovieInfo(title="Kill Bill", country="GER", rate=7.5)
# obj2 = MovieInfo(title="Fight Club", country="DEN", rate=4.6)
# sessionLocal.add_all([obj1, obj2])
#_______________________
# sessionLocal.commit()
#_________________________FILTERS__________________________ 
# movie_obj = sessionLocal.query(MovieInfo).filter_by(title = 'Kill Bill').first()
# print(movie_obj)
# print('-'*30)
# print(movie_obj.title)
# print(movie_obj.country)
# print(movie_obj.rate)

# movie_obj = sessionLocal.query(MovieInfo).filter_by(country = 'USA', title = 'Kill Bill').all()
# print(movie_obj)
# for item in movie_obj:
#     print(item.title)
#     print(item.country)
#     print(item.rate)
#     print('-'*30)

# movie_obj = sessionLocal.query(MovieInfo).filter(MovieInfo.rate > 5.0).all()
# print(movie_obj)
# for item in movie_obj:
#     print(item.title)
#     print(item.country)
#     print(item.rate)
#     print('-'*30)

# movie_obj = sessionLocal.query(MovieInfo).filter(MovieInfo.title.like("k%")).all()
# print(movie_obj)
# for item in movie_obj:
#     print(item.title)
#     print(item.country)
#     print(item.rate)
#     print('-'*30)

# movie_obj = sessionLocal.query(MovieInfo).filter(MovieInfo.country.like("%R%")).all()
# print(movie_obj)
# for item in movie_obj:
#     print(item.title)
#     print(item.country)
#     print(item.rate)
#     print('-'*30)

# movie_obj = sessionLocal.query(MovieInfo).filter(MovieInfo.title.contains("Fight")).all()
# print(movie_obj)
# for item in movie_obj:
#     print(item.title)
#     print(item.country)
#     print(item.rate)
#     print('-'*30)
#___________________________UPDATE____________________________ 
# movie_obj = sessionLocal.query(MovieInfo).filter_by(title="Inception").first()
# if movie_obj != None:
#     movie_obj.rate = 8.8
#     movie_obj.country = "IRI"
#     sessionLocal.commit()
#___________________________DELETE____________________________ 
# movie_obj = sessionLocal.query(MovieInfo).filter_by(title="Inception").first()
# if movie_obj != None:
#     sessionLocal.delete(movie_obj)
#     sessionLocal.commit()
