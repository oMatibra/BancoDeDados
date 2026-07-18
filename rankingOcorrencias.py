import pandas as pd
import sqlalchemy as sa
import sqlalchemy.orm as orm
import criacao_db_seguranca as bdv

engine = sa.create_engine('sqlite:///bd//segurancaPublica.db', echo=True)
Session = orm.sessionmaker(bind=engine)
session = Session()

''' 
Criar um script que seja capaz dde ilustrar um ranking das ocorrências(Coluna "tipo de ocorrência"), somente da cidade Duque de 
caxias(Coluna "Município"), através da quantidade(Coluna "qtdeRegistros") total de registros.
''' 

RankOcorrencias = pd.DataFrame(
                session.query(
                    bdv.ocorrencia.tipoOcorrencia.label('Tipo de ocorrência'),
                    sa.func.sum(bdv.ocorrencia.qtdeRegistros).label('Total de registros')
                ).join(
                    bdv.delegacia,
                    bdv.delegacia.codDp == bdv.ocorrencia.codDp
                ).join(
                    bdv.municipio,
                    bdv.municipio.codIbge == bdv.delegacia.codIbge
                ).where(
                    bdv.municipio.nomeMunicipio == 'Duque de Caxias'
                ).group_by(
                    bdv.ocorrencia.tipoOcorrencia
                ).order_by(
                    sa.func.sum(bdv.ocorrencia.qtdeRegistros).label('Total de registros').desc()
                )
)

print(RankOcorrencias)
