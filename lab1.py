def calculateHoursForRank(maxScore: float, studentScore: float, desiredRank: int) -> float:
    """
       Функция считающая количество часов необходимая для достижения ранга
       Необходимые баллы:
        1 ранг = 87,5% от maxScore.
        2 ранг = 75% от maxScore.
        3 ранг = 50% от maxScore.
        
        Часы = (требуемые баллы - studentScore) × 1.5, но не менее 1,5 часа.
        Если studentScore уже превышает требуемые баллы, возвращается 1,5 часа (минимальное значение).
        
    """
    match desiredRank:
        case 1:
            required = 0.85*maxScore
        case 2:
            required = 0.75*maxScore
        case 3:
            required = 0.5*maxScore
            
    return max((required - studentScore), 1.5)
    
    
# if __name__ == "__main__":
    
    
