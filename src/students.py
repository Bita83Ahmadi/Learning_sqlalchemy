from sqlalchemy import create_engine, Column, INTEGER, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker
#------------------------- Engine ---------------------------
engine = create_engine("sqlite:///Class_List.db", echo=False)
engine.connect()
#------------------------- Classes --------------------------
Base = declarative_base()

class StudentInfo(Base):
    __tablename__ = "Student"
    id = Column(INTEGER, primary_key=True)
    name = Column(String, nullable=False)
    score = Column(Float)
#--------------------------------------------#
Base.metadata.create_all(engine)
#------------------------- Session --------------------------
st = sessionmaker(bind=engine)
sessionLocal = st()
#---------------------- Example Data ------------------------
# obj1 = StudentInfo(name="Bita Ahmadi", score=20)
# obj2 = StudentInfo(name="Armita Ahmadi", score=18)
# obj3 = StudentInfo(name="Sara Kooti", score=17.5)
# obj4 = StudentInfo(name="Maryam Zaheri", score=18)
# obj5 = StudentInfo(name="Kiana Noori", score=10.75)
# sessionLocal.add_all([obj1, obj2, obj3, obj4, obj5])
# sessionLocal.commit()

#---------------------- CRUD FUNCTIONS ----------------------
def add_student(stu_name, stu_score):
    check_existing = sessionLocal.query(StudentInfo).filter(StudentInfo.name == stu_name).first()
    if check_existing is None:
        obj = StudentInfo(name=stu_name , score=stu_score)
        sessionLocal.add(obj)
        sessionLocal.commit()
        print(f"Done. \"{stu_name}\" Added.")
    else:
        print(f"\"{stu_name}\" Already Exist!")
#------ Create Test :
#add_student("Leila Bagheri", 15.25)

def show_all():
    obj = sessionLocal.query(StudentInfo).all()
    print('-'*30)
    for item in obj:
        print(f"{item.id}. {item.name}: {item.score}")
        print('-'*30)
#------ Read Test :
#show_all()

def update_student(stu_name, stu_score):
    obj = sessionLocal.query(StudentInfo).filter_by(name=stu_name).first()
    if obj != None:
        obj.score = stu_score
        sessionLocal.commit()
        print(f"Done! {stu_name}'s Score Updated.")
#------ Update Test :
#update_student("Leila Bagheri", 16.5)

def delete_student(stu_id):
    obj = sessionLocal.query(StudentInfo).filter(StudentInfo.id == stu_id).first()
    if obj != None:
        sessionLocal.delete(obj)
        sessionLocal.commit()
        print(f"Done! id {stu_id} Deleted.")
    else:
        print(f"id {stu_id} Not Exist!")
#------ Delete Test :
#delete_student(6)
