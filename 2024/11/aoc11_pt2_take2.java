import java.io.*;
import java.util.*;
import java.util.function.Function;
import java.util.stream.Collectors;

class ElevenPartTwo {

    private static ArrayList<Long> loadStones(String filename) throws IOException {
        ArrayList<Long> stones = new ArrayList<>();
        try (BufferedReader reader = new BufferedReader(new FileReader(filename))) {
            String line;
            while ((line = reader.readLine()) != null) {
                for (String numStr : line.trim().split("\\s+")) {
                    try {
                        stones.add(Long.parseLong(numStr));
                    } catch (NumberFormatException e) {
                        System.err.println("Warning: Unable to parse integer from '" + numStr + "'. Skipping.");
                    }
                }
            }
        }
        return stones;
    }

    public static <T, R> Function<T, R> memoize(Function<T, R> func) {
        Map<T, R> cache = new HashMap<>();
        return input -> cache.computeIfAbsent(input, func);
    }

    public static Function<Long, List<Long>> blinker() {
        return stone -> {
            if (stone == 0) return List.of(1L);

            String ss = Long.toString(stone);
            int length = ss.length();

            if ((length & 1) == 0) {
                long part1 = Long.parseLong(ss.substring(0, length >> 1));
                long part2 = Long.parseLong(ss.substring(length >> 1));
                List<Long> result = new ArrayList<>();
                result.add(part1);
                result.add(part2);
                return result;
            }

            return List.of(stone * 2024L);
        };
    }

    public static <T> int totalSize(List<T> stones, int n, Function<T, List<T>> function) {
        Function<T, List<T>> stoneVal = memoize(function);

        for (int i = 0; i < n; i++) {
            stones = stones.stream()
                           .flatMap(stone -> stoneVal.apply(stone).stream())
                           .collect(Collectors.toList());
        }

        return stones.size();
    }

    public static <T> long totalSize2(List<T> stones, int n, Function<T, List<T>> function) {
        Function<T, List<T>> stoneVal = memoize(function);

        // Initialize counts map to track how many of each stone we have
        Map<T, Long> counts = stones.stream()
                                    .collect(Collectors.groupingBy(s -> s, Collectors.counting()));

        for (int i = 0; i < n; i++) {
            Map<T, Long> c2 = new HashMap<>();

            counts.forEach((stone, count) -> {
                List<T> res = stoneVal.apply(stone);
                if (res.size() > 1) {
                    c2.merge(res.get(0), count, Long::sum);
                    c2.merge(res.get(1), count, Long::sum);
                } else {
                    c2.merge(res.get(0), count, Long::sum);
                }
            });

            counts = c2; // Replace the count list
        }

        // Return the sum of the values in the counts map
        return counts.values().stream().reduce(0L, Long::sum);
    }


    public static void main(String[] args) {
        Function<Long, List<Long>> memoizedBlinker = memoize(blinker());

        ArrayList<Long> stones = null;
        try {
            stones = loadStones("aoc11.text");
        } catch (IOException e) {
            e.printStackTrace();
        }

        //int result = totalSize(stones, Integer.parseInt(args[0]), memoizedBlinker);
        long result = totalSize2(stones, Integer.parseInt(args[0]), memoizedBlinker);
        System.out.println("Total stones: " + result);
    }

}
