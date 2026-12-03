import java.io.*;
import java.util.*;

class ValueTables {

    private final Map<Long, Long> valueTable1;
    private final Map<Long, long[]> valueTable2;
    private final long HARDV;

    public ValueTables(long hardv) {
        this.HARDV = hardv;
        valueTable1 = new HashMap<>();
        valueTable2 = new HashMap<>();
        generateTables();
    }

    public Map<Long, Long> getValueTable1() {
        return valueTable1;
    }

    public Map<Long, long[]> getValueTable2() {
        return valueTable2;
    }

    private void generateTables() {
        valueTable1.put(0L, 1L);

        for (long n = 1; n < 10; n++) {
            valueTable1.put(n, n * HARDV);
            if (n < 5) {
                populateValueTable2(valueTable2, n * HARDV);
            } else {
                long squaredValue = n * HARDV * HARDV;
                valueTable1.put(n * HARDV, squaredValue);
                if (Long.toString(squaredValue).length() == 8) {
                    populateValueTable2(valueTable2, squaredValue);
                }
            }
        }
    }

    private void populateValueTable2(Map<Long, long[]> table, long number) {
        String nstr = Long.toString(number);
        int len = nstr.length();
        int mid = len / 2;

        long nstr1 = Long.parseLong(nstr.substring(0, mid));
        long nstr2 = Long.parseLong(nstr.substring(mid));

        table.put(number, new long[]{nstr1, nstr2});

        processDigits(table, nstr1);
        processDigits(table, nstr2);
    }

    private void processDigits(Map<Long, long[]> table, long number) {
        String str = Long.toString(number);
        if (str.length() == 2) {
            table.put(number, new long[]{
                Character.getNumericValue(str.charAt(0)),
                Character.getNumericValue(str.charAt(1))
            });
        } else if (str.length() == 4) {
            long part1 = Long.parseLong(str.substring(0, 2));
            long part2 = Long.parseLong(str.substring(2));
            table.put(number, new long[]{part1, part2});
            processDigits(table, part1);
            processDigits(table, part2);
        }
    }
}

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

    public static void main(String[] args) {

        // System.out.printf("Cores: %d%n", Runtime.getRuntime().availableProcessors());

        ArrayList<Long> piles = null;
        try {
            piles = loadStones("aoc11.text");
        } catch (IOException e) {
            e.printStackTrace();
        }

        ValueTables vt = new ValueTables(2024L);
        Map<Long, Long> vt1 = vt.getValueTable1();
        Map<Long, long[]> vt2 = vt.getValueTable2();

        int blinks = Integer.parseInt(args[0]);
        long counter = 0;
        ArrayList<Long> stones = new ArrayList<>();
        for (long pile : piles) {
            // System.out.printf("Pile: %d%nBlink: ", pile);
            stones.clear();
            stones.add(pile);
            for (int i = 0; i < blinks; i++) {
                // System.out.printf("%d ", i+1);
                int numStones = stones.size();
                for (int j = 0; j < numStones; j++) {
                    if (stones.get(j) == 0) {
                        stones.set(j, 1L);
                    } else
                    if (vt1.containsKey(stones.get(j))) {
                        stones.set(j, vt1.get(stones.get(j)));
                    } else
                    if (vt2.containsKey(stones.get(j))) {
                        long[] values = vt2.get(stones.get(j));
                        stones.set(j, values[0]);
                        stones.add(values[1]);
                    } else
                    if ((String.valueOf(stones.get(j)).length() & 1) == 0) {
                        String stone = stones.get(j).toString();
                        int mid = stone.length() >> 1;
                        stones.set(j, Long.parseLong(stone.substring(0, mid)));
                        stones.add(Long.parseLong(stone.substring(mid)));
                    } else {
                        stones.set(j, stones.get(j)*2024);
                    }
                }
            }
            // System.out.printf("%n");
            counter += stones.size();
        }
        System.out.printf("Stones: %d%n", counter);
    }
}
