import sqlalchemy as sa
import sqlalchemy.orm as orm

# crie a engrenagem do banco de dados SQLite
engine = sa.create_engine('sqlite:///bd//segurancaPublica.db', echo=True)

# criar a declarative base
Base = orm.declarative_base()

# criar as classes das tabelas para criação do banco de dados
class regiao(Base):
                __tablename__ = 'tbRegiao'
                idRegiao = sa.Column(sa.Integer, primary_key=True, index=True)
                nomeRegiao = sa.Column(sa.VARCHAR(100), nullable=False)
                descricaoRegiao = sa.Column(sa.VARCHAR(100))

class municipio(Base):
                __tablename__ = 'tbMunicipio'
                codIbge = sa.Column(sa.Integer, primary_key=True, index=True)
                idRegiao = sa.Column(sa.Integer, sa.ForeignKey('tbRegiao.idRegiao', ondelete='no action', onupdate='no action'), nullable=False)
                nomeMunicipio = sa.Column(sa.VARCHAR(100), nullable=False)
                populacaoMunicipio = sa.Column(sa.VARCHAR(100), nullable=False)
                ufMunicipio = sa.Column(sa.VARCHAR(2), nullable=False)

class delegacia(Base):
                __tablename__ = 'tbDelegacia'
                codDp = sa.Column(sa.Integer, primary_key=True, index=True)
                codIbge = sa.Column(sa.Integer, sa.ForeignKey('tbMunicipio.codIbge', ondelete='no action', onupdate='cascade'), nullable=False)
                nomeDelegacia = sa.Column(sa.VARCHAR(100), nullable=False)
                enderecoDelegacia = sa.Column(sa.VARCHAR(100), nullable=False)

class responsavel(Base):
                __tablename__ = 'tbResponsavel'
                idResponsavel = sa.Column(sa.Integer, primary_key=True, index=True)
                codDp = sa.Column(sa.Integer, sa.ForeignKey('tbDelegacia.codDp', ondelete='no action', onupdate='cascade'), nullable=False)
                nomeResponsavel = sa.Column(sa.VARCHAR(100), nullable=False)
                dataNomeacao = sa.Column(sa.DATE, nullable=False)

class ocorrencia(Base):
                __tablename__ = 'tbOcorrencia'
                idOcorrencia = sa.Column(sa.Integer, primary_key=True, index=True)
                codDp = sa.Column(sa.Integer, sa.ForeignKey('tbDelegacia.codDp', ondelete='no action', onupdate='no action'), nullable=False)
                anoOcorrencia = sa.Column(sa.Integer, nullable=False)
                mesOcorrencia = sa.Column(sa.Integer, nullable=False)
                tipoOcorrencia = sa.Column(sa.VARCHAR(100), nullable=False)
                qtdeRegistros = sa.Column(sa.Integer, nullable=False)
                dataAtualizacao = sa.Column(sa.DATE, nullable=False)

# criar o banco de dados com tratamento de exceção
try:
    Base.metadata.create_all(engine)
    print("Banco de dados criado com sucesso!")
except ValueError:
        ValueError()

# fechar a conexão com o banco de dados
engine.dispose()