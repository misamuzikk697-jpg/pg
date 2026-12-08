from abc import ABC, abstractmethod

class Piece(ABC):
    def __init__(self, color, position):
        """
        Inicializuje šachovou figurku.
        
        :param color: Barva figurky ('white' nebo 'black').
        :param position: Aktuální pozice na šachovnici jako tuple (row, col).
        """
        self.__color = color
        self.__position = position

    @abstractmethod
    def possible_moves(self):
        """
        Vrací všechny možné pohyby figurky.
        Musí být implementováno v podtřídách.
        
        :return: Seznam možných pozic [(row, col), ...].
        """
        pass

    @staticmethod
    def is_position_on_board(position):
        return 1 <= position[0] <= 8 and 1 <= position[1] <= 8

    @property
    def color(self):
        return self.__color

    @property
    def position(self):
        return self.__position

    @position.setter
    def position(self, new_postion):
        self.__position = new_postion

    def __str__(self):
        return f'Piece({self.color}) at position {self.position}'


class Pawn(Piece):
    def possible_moves(self):
        """
        Vrací všechny možné tahy pěšáka (pouze pohyb vpřed, bez braní).
        Bílý pěšák zvyšuje číslo řádku, černý ho snižuje.
        Ze základní řady (bílý řádek 2, černý řádek 7) může jít o 1 nebo 2 pole.
        
        :return: Seznam možných pozic [(row, col), ...].
        """
        row, col = self.position
        if self.color == 'white':
            direction = 1
            start_row = 2
        else:
            direction = -1
            start_row = 7

        moves = [(row + direction, col)]
        # Ze základního postavení může pěšák o dvě pole
        if row == start_row:
            moves.append((row + 2 * direction, col))

        # Filtruje tahy, které jsou mimo šachovnici
        final_moves = []
        for move in moves:
            if self.is_position_on_board(move):
                final_moves.append(move)
        return final_moves
    
    def __str__(self):
        return f'Pawn({self.color}) at position {self.position}'


class Knight(Piece):
    def possible_moves(self):
        """
        Vrací všechny možné tahy jezdce.
        
        :return: Seznam možných pozic [(row, col), ...].
        """
        row, col = self.position
        moves = [
            (row + 2, col + 1), (row + 2, col - 1),
            (row - 2, col + 1), (row - 2, col - 1),
            (row + 1, col + 2), (row + 1, col - 2),
            (row - 1, col + 2), (row - 1, col - 2)
        ]
        # Filtruje tahy, které jsou mimo šachovnici
        final_moves = []
        for move in moves:
            if self.is_position_on_board(move):
                final_moves.append(move)
        return final_moves

    def __str__(self):
        return f'Knight({self.color}) at position {self.position}'


class Bishop(Piece):
    def possible_moves(self):
        """
        Vrací všechny možné tahy střelce (libovolně daleko po diagonálách).
        
        :return: Seznam možných pozic [(row, col), ...].
        """
        row, col = self.position
        directions = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
        final_moves = []
        for d_row, d_col in directions:
            for step in range(1, 8):
                move = (row + d_row * step, col + d_col * step)
                if self.is_position_on_board(move):
                    final_moves.append(move)
        return final_moves

    def __str__(self):
        return f'Bishop({self.color}) at position {self.position}'


class Rook(Piece):
    def possible_moves(self):
        """
        Vrací všechny možné tahy věže (libovolně daleko po řádku a sloupci).
        
        :return: Seznam možných pozic [(row, col), ...].
        """
        row, col = self.position
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        final_moves = []
        for d_row, d_col in directions:
            for step in range(1, 8):
                move = (row + d_row * step, col + d_col * step)
                if self.is_position_on_board(move):
                    final_moves.append(move)
        return final_moves

    def __str__(self):
        return f'Rook({self.color}) at position {self.position}'


class Queen(Piece):
    def possible_moves(self):
        """
        Vrací všechny možné tahy dámy (kombinace tahů věže a střelce).
        
        :return: Seznam možných pozic [(row, col), ...].
        """
        row, col = self.position
        directions = [
            (1, 0), (-1, 0), (0, 1), (0, -1),
            (1, 1), (1, -1), (-1, 1), (-1, -1)
        ]
        final_moves = []
        for d_row, d_col in directions:
            for step in range(1, 8):
                move = (row + d_row * step, col + d_col * step)
                if self.is_position_on_board(move):
                    final_moves.append(move)
        return final_moves

    def __str__(self):
        return f'Queen({self.color}) at position {self.position}'


class King(Piece):
    def possible_moves(self):
        """
        Vrací všechny možné tahy krále (o jedno pole všemi směry).
        
        :return: Seznam možných pozic [(row, col), ...].
        """
        row, col = self.position
        moves = [
            (row + 1, col), (row - 1, col),
            (row, col + 1), (row, col - 1),
            (row + 1, col + 1), (row + 1, col - 1),
            (row - 1, col + 1), (row - 1, col - 1)
        ]
        # Filtruje tahy, které jsou mimo šachovnici
        final_moves = []
        for move in moves:
            if self.is_position_on_board(move):
                final_moves.append(move)
        return final_moves

    def __str__(self):
        return f'King({self.color}) at position {self.position}'


if __name__ == "__main__":
    pieces = [
        Pawn("white", (2, 3)),
        Pawn("black", (7, 3)),
        Knight("black", (1, 2)),
        Bishop("white", (4, 4)),
        Rook("white", (1, 1)),
        Queen("black", (4, 4)),
        King("white", (1, 5)),
    ]
    for piece in pieces:
        print(piece)
        print(piece.possible_moves())
