class Student:
    def __init__(self, name, score):
        self.__name = name
        self.__score = None
        self.__grade = None
        self.score = score 

    @property
    def name(self):
        return self.__name
    
    @name.setter
    def name(self, value):
        self.__name = value

    @property
    def score(self):
        return self.__score

    @score.setter
    def score(self, value):
        if 0 <= value <= 100:
            self.__score = value
            self.__update_grade()
        else:
            print("Error: Nilai harus di antara 0 - 100!")

    def __update_grade(self):
        if self.__score >= 90:
            self.__grade = 'A'
        elif self.__score >= 80:
            self.__grade = 'B'
        elif self.__score >= 70:
            self.__grade = 'C'
        elif self.__score >= 60:
            self.__grade = 'D'
        else:
            self.__grade = 'E'

    def show_info(self):
        print(f"Nama Mahasiswa: {self.__name}")
        print(f"Nilai: {self.__score}")
        print(f"Grade: {self.__grade}")

    def __del__(self):
        print(f"Data mahasiswa {self.__name} telah dihapus dari sistem.")

def main():
    mhs = Student("suga", 87)
    mhs.show_info()

    print("\nNilai diubah...")
    
    mhs.score = 93
    mhs.show_info()
    print("")

if __name__ == "__main__":
    main()