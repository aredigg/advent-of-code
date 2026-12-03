import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.concurrent.locks.ReentrantLock;

class BlinkerSimulation {
    private static final int BLINKS = 25;
    private static final int HARDV = 2024;
    private static final Map<Integer, Integer> VALUE_TABLE1 = new HashMap<>();
    private static final Map<Integer, int[]> VALUE_TABLE2 = new HashMap<>();

    static {
        VALUE_TABLE1.put(0, 1);

        for (int n = 1; n < 10; n++) {
 VALUE_TABLE1.put(n, n * HARDV);
        }

        for (int n = 1; n < 5; n++) {
            int value = n * HARDV;
            String nstr = Integer.toString(value);
            int nstr1 = Integer.parseInt(nstr.substring(0, 2));
            int nstr2 = Integer.parseInt(nstr.substring(2));
            VALUE_TABLE2.put(value, new int[]{nstr1, nstr2});
            VALUE_TABLE2.put(nstr1, new int[]{Integer.parseInt(nstr.substring(0, 1)), Integer.parseInt(nstr.substring(1))});
            VALUE_TABLE2.put(nstr2, new int[]{Integer.parseInt(nstr.substring(0, 1)), Integer.parseInt(nstr.substring(1))});
        }

        for (int n = 5; n < 10; n++) {
            int value = n * HARDV * HARDV;
            String nstr = Integer.toString(value);
            if (nstr.length() == 8) {
                int nstr1 = Integer.parseInt(nstr.substring(0, 4));
                int nstr2 = Integer.parseInt(nstr.substring(4));
                VALUE_TABLE2.put(value, new int[]{nstr1, nstr2});
                processTableEntries(nstr1);
                processTableEntries(nstr2);
            }
        }
    }

    private static void processTableEntries(int value) {
        String str = Integer.toString(value);
        if (str.length() == 4) {
            int nstr1 = Integer.parseInt(str.substring(0, 2));
            int nstr2 = Integer.parseInt(str.substring(2));
            VALUE_TABLE2.put(value, new int[]{nstr1, nstr2});
            if (Integer.toString(nstr1).length() == 2) {
                VALUE_TABLE2.put(nstr1, new int[]{Integer.parseInt(Integer.toString(nstr1).substring(0, 1)), Integer.parseInt(Integer.toString(nstr1).substring(1))});
            }
            if (Integer.toString(nstr2).length() == 2) {
                VALUE_TABLE2.put(nstr2, new int[]{Integer.parseInt(Integer.toString(nstr2).substring(0, 1)), Integer.parseInt(Integer.toString(nstr2).substring(1))});
            }
        }
    }

    private static List<Integer> blinkerPiles(List<Integer> pile, AtomicInteger lead, ReentrantLock lock) {
        boolean printProcess = false;
        if (lead.get() == -1) {
            lock.lock();
            try {
                if (lead.get() == -1) {
                    lead.set((int) Thread.currentThread().getId());
                    printProcess = true;
                }
            } finally {
                lock.unlock();
            }
        }

        long start = System.currentTimeMillis();
        long previous = start;
        Map<Integer, Integer> values = new HashMap<>();
        for (int i = 0; i < BLINKS; i++) {
            if (printProcess) {
                long lapTime = System.currentTimeMillis() - start;
                System.out.printf("%2d %7.2f s, lead stones %12d%n", i + 1, lapTime / 1000.0, pile.size());
                previous = lapTime;
            }

            int stonesInPile = pile.size();
            for (int index = 0; index < stonesInPile; index++) {
                int stone = pile.get(index);
                values.put(stone, values.getOrDefault(stone, 0) + 1);

                if (VALUE_TABLE1.containsKey(stone)) {
                    pile.set(index, VALUE_TABLE1.get(stone));
                } else if (VALUE_TABLE2.containsKey(stone)) {
                    int[] pair = VALUE_TABLE2.get(stone);
                    pile.set(index, pair[0]);
                    pile.add(pair[1]);
                } else if ((stone > 9 || (10000 > stone && stone >= 100000)) && Integer.toString(stone).length() % 2 == 0) {
                    String stoneStr = Integer.toString(stone);
                    int mid = stoneStr.length() / 2;
                    pile.set(index, Integer.parseInt(stoneStr.substring(0, mid)));
                    pile.add(Integer.parseInt(stoneStr.substring(mid)));
                } else {
                    pile.set(index, stone * HARDV);
                }
            }
        }

        values.entrySet().stream()
            .filter(e -> e.getValue() > 1000 && !VALUE_TABLE1.containsKey(e.getKey()) && !VALUE_TABLE2.containsKey(e.getKey()))
            .forEach(e -> System.out.printf("%12d: %5d%n", e.getKey(), e.getValue()));

        return pile;
    }

    private static void processFile(String filename) {
        try (BufferedReader reader = new BufferedReader(new FileReader(filename));
             PrintWriter writer = new PrintWriter(new FileWriter(filename + "-" + BLINKS + ".out"))) {

            ExecutorService executorService = Executors.newWorkStealingPool();
            List<Future<List<Integer>>> futures = new ArrayList<>();

            AtomicInteger lead = new AtomicInteger(-1);
            ReentrantLock lock = new ReentrantLock();

            String line;
            while ((line = reader.readLine()) != null) {
                List<Integer> allStones = new ArrayList<>();
                for (String stoneStr : line.trim().split("\\s+")) {
                    allStones.add(Integer.parseInt(stoneStr));
                }

                int numCores = Runtime.getRuntime().availableProcessors();
                for (int i = 0; i < allStones.size(); i += numCores) {
                    List<Integer> subList = allStones.subList(i, Math.min(i + numCores, allStones.size()));

                    futures.add(executorService.submit(() -> blinkerPiles(new ArrayList<>(subList), lead, lock)));
                }
            }

            for (Future<List<Integer>> future : futures) {
                List<Integer> stones = future.get();
                stones.forEach(stone -> writer.print(stone + " "));
            }

            System.out.println("Processing completed.");

        } catch (IOException | InterruptedException | ExecutionException e) {
            e.printStackTrace();
        }
    }

    public static void main(String[] args) {
        processFile("aoc11.text");
    }
}
