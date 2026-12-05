import System.IO
import Data.List

getMostCommonIds :: [(Int, Int)] -> [(Int, Int)]
getMostCommonIds [] = []
getMostCommonIds (xs) = 
    let most_appearing = take 3 (reverse ((sort (map snd xs))))
    in filter (\(_, y) -> y `elem` most_appearing) xs

getAnswer :: [(Int, Int)] -> Int
getAnswer [] = 0
getAnswer (xs) =
    let mult_ids_by_count = [x | (x, _) <- xs]
    in product mult_ids_by_count

main = do
    handle <- openFile "puzzle_input" ReadMode
    contents <- hGetContents handle
    let input = [read str :: Int | str <- (lines contents)]

    -- TODO: Look into how the statement below actually works.
    let sorted = map (\l@(x:xs) -> (x,length l)) . group . sort $ input
    let test = maximum sorted
    let test2 = minimum sorted

    putStr "Answer: "
    putStrLn (show (getAnswer(getMostCommonIds sorted)))

    hClose handle
