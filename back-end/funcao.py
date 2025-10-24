from conexao import conector

def criar_tabela():
    conexao, cursor = conector()
    if conexao:
        try:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS filmes (
                id INT AUTO_INCREMENT PRIMARY KEY,
                titulo TEXT NOT NULL,
                genero TEXT NOT NULL,
                ano INT NOT NULL,
                nota FLOAT
                )
            """)
            conexao.commit()
        except Escepti as erro:
            print(f"Erro ao criar a tabela {erro}")
        finally:
            cursor.close()
            conexao.close()

def cadastrar_filme(titulo, genero, ano, nota):
    conexao, cursor = conector()
    if conexao:
        try:
            cursor.execute(
                "INSERT INTO filmes (titulo, genero, ano, nota) VALUES (%s, %s, %s, %s)",
                (titulo, genero, ano, nota)
                )
            conexao.commit()
        except Esception as erro:
            print(f"Erro ao cadastrar o filme {erro}")
        finally:
            cursor.close()
            conexao.close()
            
# cadastrar_filme("Batman: O Cavaleiro das Trevas", "ação", 2008, 10)

def listar_filmes():
    conexao, cursor = conector()
    if conexao:
        try:
            cursor.execute(
                "SELECT * FROM filmes ORDER BY id"
            )
            return cursor.fetchall()
        except Exception as erro:
            print(f"Erro a listar os filmes: {erro}")
            return[]
        finally:
            cursor.close()
            conexao.close()

# print(listar_filmes())


def atualizar_filme(id_filme, nova_nota):
    conexao, cursor = conector()
    if conexao:
        try:
            cursor.execute(
                "UPDATE filmes SET nota = %s WHERE id = %s", (nova_nota, id_filme)
                )
            conexao.commit()
        except Exception as erro:
            print(f"Erro ao atualizar o filme {erro}")
   
        finally:
            cursor.close()
            conexao.commit()

# atualizar_filme(1, 3)


def deletar_filme(id_filme):
    conexao, cursor = conector()
    if conexao:
        try:
            cursor.execute(
                "DELETE FROM filmes WHERE id = %s", (id_filme,)
                )
            conexao.commit()
        except Exception as erro:
            print(f"Erro ao deletar o filme {erro}")
   
        finally:
            cursor.close()
            conexao.commit()
# print(deletar_filme(2))