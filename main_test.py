from database.dao import DAO
for coll in DAO.get_all_collegamenti():
    print(coll)

for mag in DAO.get_all_magazzini():
    print(mag)