import sqlite3, numpy as np

Array = lambda A,dtype=np.float32: np.array(A, dtype=dtype)
Rint = lambda x,dec=3: np.round(x, decimals=dec) if type(x)==np.ndarray else float(np.round(x, decimals=dec))
Mean = lambda x: Rint(np.mean(x))
npra = np.random



#* Magic class
#:: A part of SQLitedbController
class TableObject:
   def __init__(self, db, Name, Marks, Matrix):
      self.db, self.Name, self.K, self.M = db, Name, Marks, Matrix
      self.Nc = [ i for i in range(self.M.shape[1]) if all( isinstance(x,(int,float,np.number)) for x in self.M[:,i] ) ]
   __getitem__ = lambda _,i: _.M[i] #<< TableObject[i]
   __iter__ = lambda _: iter(_.M)  #? Loop #<< for x in TableObject
   __repr__ = lambda _: f"<TableObject:{_.Name}:{_.K}>" #<< print(TableObject)
   __setitem__ = lambda s,cr,d: (s.M[cr[1]].__setitem__(s.K.index(cr[0]), d), s.Updb()) [0]
   __add__  = lambda s,x: s.A( lambda a,b:a+b, x)
   __sub__  = lambda s,x: s.A( lambda a,b:a-b, x)
   __mul__  = lambda s,x: s.A( lambda a,b:a*b, x)
   __pow__  = lambda s,x: s.A( lambda a,b:a**b, x)
   A = lambda s,f,x:( [ s.M.__setitem__( (slice(None), i), f(s.M[:, i], x) ) for i in s.Nc ], s.Updb(), s )[2]
   Reload = Refresh = lambda _: setattr(_, "M", _.db.select(_.Name))
   Updb = lambda _:[ _.db.Action(f"UPDATE {_.Name} SET {','.join(f'{k}=?'for k in _.K)} WHERE rowid=?", (*r, i+1) ) for i,r in enumerate(_.M) ]


#@ Opration-based
class SQLitedbController:
   def __init__(self, dbName, AUTOPATHADD="./db/"):
      self.dbName = dbName if AUTOPATHADD==False else AUTOPATHADD+dbName
      self.dbFileName = dbName
      self.__LoadTables__()

   __repr__ = lambda _: f"<SQLiteObject:{_.dbFileName}>"

   def __iadd__(self, newTable):
      if isinstance(newTable, TableObject):
         self.Tables.append(newTable)
         self.create(Tabelname=newTable.Name, ColCells=newTable.K)
      else: raise ValueError("just a TableObject can iadd to SQLitedbController")

   def ActionQuery(self, Query, Params=(), Return=False):
      with sqlite3.connect(self.dbName, isolation_level=None) as db:
         E = db.cursor().execute(Query, Params)
         if Return: return [ list(e) for e in E ]
   Action = ACTION = ActionQuery

   def CREATE(self, Tabelname, ColCells:list):
      self.Action(f"""CREATE TABLE IF NOT EXISTS {Tabelname}({'\n, '.join(ColCell)})""")
      return self.ActionQuery(f"SELECT * FROM {Tabelname}")
   create = CREATE

   def __LoadTables__(self):
      self.Tables = [] #$ AutoReset
      for T in self.__Tables__():
         Marks = [i[1] for i in self.Action(f"PRAGMA table_info({T[0]});", Return=True)]
         self.Tables.append( TableObject( db=self, Name=T[0], Marks=Marks, Matrix=np.asarray(self.select(T[0])) ) )

   __Tables__ = lambda _: _.Action(f"SELECT name FROM sqlite_master WHERE type='table';", Return=True)

   def SELECT(self, FROM, SELECT="*", filterQuery=""):
      GetterQuery = f"SELECT {SELECT} FROM {FROM} {"WHERE "+filterQuery if filterQuery!="" else ""}"
      filtered = self.Action(GetterQuery, Return=True)
      return filtered
   search = select = SELECT





