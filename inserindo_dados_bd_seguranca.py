import pandas as pd
import sqlalchemy as sa
import sqlalchemy.orm as orm
import criacao_db_seguranca as bdv

# endereco do arquivo Excel
endereco_arquivo = './Dadosteste/Dados.xlsx'

# importar dados
dfRegiao = pd.DataFrame(pd.read_excel(endereco_arquivo, sheet_name='REGIAO'))
dfMunicipio = pd.DataFrame(pd.read_excel(endereco_arquivo, sheet_name='MUNICIPIO'))
dfDelegacia = pd.DataFrame(pd.read_excel(endereco_arquivo, sheet_name='DELEGACIA'))
dfResponsavel = pd.DataFrame(pd.read_excel(endereco_arquivo, sheet_name='RESPONSAVEL'))
dfOcorrencia = pd.DataFrame(pd.read_excel(endereco_arquivo, sheet_name='OCORRENCIA'))

# Criando engrenagem do BD SQLite
engine = sa.create_engine('sqlite:///bd//segurancaPublica.db', echo=True)

# Criando sessão do BD
Session = orm.sessionmaker(bind=engine)
Session = Session()

# Conectar com o BD 
conn = engine.connect()
metadata = sa.schema.MetaData()
metadata.reflect(bind=engine)

# Inserindo dados na tabela tbRegiao
dados_regiao = dfRegiao.to_dict(orient='records')
meta_regiao = sa.Table(bdv.regiao.__tablename__, metadata, autoload_with=engine)
try:
    conn.execute(meta_regiao.insert(), dados_regiao)
    Session.commit()
    conn.commit()
    
except ValueError:
    ValueError()

# Inserindo dados na tabela tbMunicipio
dados_municipio = dfMunicipio.to_dict(orient='records')
meta_municipio = sa.Table(bdv.municipio.__tablename__, metadata, autoload_with=engine)
try:
    conn.execute(meta_municipio.insert(), dados_municipio)
    Session.commit()
    conn.commit()
    
except ValueError:
    ValueError()

# Inserindo dados na tabela tbDelegacia
dados_delegacia = dfDelegacia.to_dict(orient='records')
meta_delegacia = sa.Table(bdv.delegacia.__tablename__, metadata, autoload_with=engine)
try:
    conn.execute(meta_delegacia.insert(), dados_delegacia)
    Session.commit()
    conn.commit()
    
except ValueError:
    ValueError()

# Inserindo dados na tabela tbResponsavel
dados_responsavel = dfResponsavel.to_dict(orient='records')
meta_responsavel = sa.Table(bdv.responsavel.__tablename__, metadata, autoload_with=engine)
try:
    conn.execute(meta_responsavel.insert(), dados_responsavel)
    Session.commit()
    conn.commit()
    
except ValueError:
    ValueError()

# Inserindo dados na tabela tbOcorrencia
dados_ocorrencia = dfOcorrencia.to_dict(orient='records')
meta_ocorrencia = sa.Table(bdv.ocorrencia.__tablename__, metadata, autoload_with=engine)
try:
    conn.execute(meta_ocorrencia.insert(), dados_ocorrencia)
    Session.commit()
    conn.commit()
    
except ValueError:
    ValueError()

print("Dados inseridos com sucesso!")

#fechar a conexão com o banco de dados
conn.close()

#fechaar a sessão com o banco de dados
Session.close_all()

#fechar a engrenagem do banco de dados
engine.dispose()