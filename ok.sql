-- MySQL dump 10.13  Distrib 8.0.40, for Win64 (x86_64)
--
-- Host: localhost    Database: pc
-- ------------------------------------------------------
-- Server version	8.0.40

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `cpu_prices`
--

DROP TABLE IF EXISTS `cpu_prices`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `cpu_prices` (
  `id` int NOT NULL AUTO_INCREMENT,
  `model` varchar(255) NOT NULL,
  `price` int NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `cpu_prices`
--

LOCK TABLES `cpu_prices` WRITE;
/*!40000 ALTER TABLE `cpu_prices` DISABLE KEYS */;
INSERT INTO `cpu_prices` VALUES (1,'AMD Ryzen 9 7950X',80000),(2,'Intel Core i9-13900K',90000),(3,'AMD Ryzen Threadripper Pro 5995WX',100000),(4,'Intel Core i9-14900K',77600),(5,'AMD Ryzen 9 7900X3D',80000),(6,'AMD Ryzen 5 5600X',15000),(7,'Intel Core i3-12100F',25000),(8,'AMD Ryzen 3 4100',20000),(9,'Intel Pentium Gold G7400',22000),(10,'AMD Athlon 3000G',23000);
/*!40000 ALTER TABLE `cpu_prices` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `gpu_prices`
--

DROP TABLE IF EXISTS `gpu_prices`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `gpu_prices` (
  `id` int NOT NULL AUTO_INCREMENT,
  `model` varchar(255) NOT NULL,
  `price` int NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `gpu_prices`
--

LOCK TABLES `gpu_prices` WRITE;
/*!40000 ALTER TABLE `gpu_prices` DISABLE KEYS */;
INSERT INTO `gpu_prices` VALUES (1,'NVIDIA GeForce RTX 4090',100000),(2,'AMD Radeon RX 7900 XTX',90000),(3,'NVIDIA GeForce RTX 4080',80000),(4,'AMD Radeon RX 7900 XT',75000),(5,'NVIDIA GeForce RTX 3090 Ti',85000),(6,'NVIDIA GeForce GTX 1660 Super',20000),(7,'AMD Radeon RX 6600',25000),(8,'NVIDIA GeForce GTX 1650',15000),(9,'AMD Radeon RX 6500 XT',12000),(10,'Intel Arc A380',18000);
/*!40000 ALTER TABLE `gpu_prices` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `log`
--

DROP TABLE IF EXISTS `log`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `log` (
  `gid` varchar(50) NOT NULL,
  `passs` varchar(15) DEFAULT NULL,
  PRIMARY KEY (`gid`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `log`
--

LOCK TABLES `log` WRITE;
/*!40000 ALTER TABLE `log` DISABLE KEYS */;
INSERT INTO `log` VALUES ('anshul','1234'),('dhananjay','sode123'),('nigga','sode'),('tejas','tejas123'),('texas','12345');
/*!40000 ALTER TABLE `log` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `monitor_prices`
--

DROP TABLE IF EXISTS `monitor_prices`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `monitor_prices` (
  `id` int NOT NULL AUTO_INCREMENT,
  `model` varchar(255) NOT NULL,
  `price` int NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `monitor_prices`
--

LOCK TABLES `monitor_prices` WRITE;
/*!40000 ALTER TABLE `monitor_prices` DISABLE KEYS */;
INSERT INTO `monitor_prices` VALUES (1,'ASUS ROG Swift PG259QN',70000),(2,'Alienware AW3423DWF',50000),(3,'Samsung Odyssey G9',68000),(4,'Acer Predator X27',100000),(5,'LG UltraGear 27GP950-B',70000),(6,'Dell UltraSharp U2723QE',20000),(7,'BenQ PD3220U',25000),(8,'ASUS ProArt PA32UCX',22500),(9,'EIZO ColorEdge CG319X',30000),(10,'LG 34WK95U-W',29000);
/*!40000 ALTER TABLE `monitor_prices` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `motherboard_models`
--

DROP TABLE IF EXISTS `motherboard_models`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `motherboard_models` (
  `id` int NOT NULL AUTO_INCREMENT,
  `model` varchar(255) NOT NULL,
  `price` int NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `motherboard_models`
--

LOCK TABLES `motherboard_models` WRITE;
/*!40000 ALTER TABLE `motherboard_models` DISABLE KEYS */;
INSERT INTO `motherboard_models` VALUES (1,'ASUS ROG Maximus Z790 Extreme (Intel)',50000),(2,'MSI MEG Z690 Godlike (Intel)',45000),(3,'ASUS ROG Crosshair X670E Hero (AMD)',40000),(4,'Gigabyte X670E AORUS Xtreme (AMD)',42000),(5,'ASRock X570 Taichi (AMD)',35000),(6,'ASUS Prime B550M-A WiFi (AMD)',20000),(7,'Gigabyte B460M DS3H (Intel)',15000),(8,'MSI PRO A520M-A PRO (AMD)',12000),(9,'ASRock H510M-HDV/M.2 (Intel)',10000),(10,'Biostar A320MH (AMD)',8000);
/*!40000 ALTER TABLE `motherboard_models` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `p_items`
--

DROP TABLE IF EXISTS `p_items`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `p_items` (
  `product` varchar(30) DEFAULT NULL,
  `p_price` int DEFAULT NULL,
  `quantity` int DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `p_items`
--

LOCK TABLES `p_items` WRITE;
/*!40000 ALTER TABLE `p_items` DISABLE KEYS */;
INSERT INTO `p_items` VALUES ('samsung a14',10326,1),('i9 10090h',8828,2),('rtx 3060',11501,3),('ax45 4gb',1416,4);
/*!40000 ALTER TABLE `p_items` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `pc_cabinets`
--

DROP TABLE IF EXISTS `pc_cabinets`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `pc_cabinets` (
  `id` int NOT NULL AUTO_INCREMENT,
  `model` varchar(255) NOT NULL,
  `type` varchar(50) NOT NULL,
  `price` int NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `pc_cabinets`
--

LOCK TABLES `pc_cabinets` WRITE;
/*!40000 ALTER TABLE `pc_cabinets` DISABLE KEYS */;
INSERT INTO `pc_cabinets` VALUES (1,'Corsair Obsidian Series 1000D','High-End',20000),(2,'Lian Li PC-O11 Dynamic XL','High-End',25000),(3,'NZXT H9 Flow','High-End',26000),(4,'Cooler Master Cosmos C700M','High-End',30000),(5,'Thermaltake Tower 900','High-End',34000),(6,'Cooler Master MasterBox Q300L','Budget-Friendly',10000),(7,'DeepCool Matrexx 55 V3','Budget-Friendly',6000),(8,'Antec NX410','Budget-Friendly',4000),(9,'Thermaltake Versa H18','Budget-Friendly',3600),(10,'Zebronics Zeb-Cronus','Budget-Friendly',2000);
/*!40000 ALTER TABLE `pc_cabinets` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `psu_models`
--

DROP TABLE IF EXISTS `psu_models`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `psu_models` (
  `id` int NOT NULL AUTO_INCREMENT,
  `model` varchar(255) NOT NULL,
  `price` int NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `psu_models`
--

LOCK TABLES `psu_models` WRITE;
/*!40000 ALTER TABLE `psu_models` DISABLE KEYS */;
INSERT INTO `psu_models` VALUES (1,'Corsair RM850x',12000),(2,'EVGA SuperNOVA 850 G5',11000),(3,'Seasonic FOCUS GX-850',13000),(4,'Cooler Master V850',11500),(5,'Thermaltake Toughpower GF1 850W',12500);
/*!40000 ALTER TABLE `psu_models` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `ram_prices`
--

DROP TABLE IF EXISTS `ram_prices`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `ram_prices` (
  `id` int NOT NULL AUTO_INCREMENT,
  `model` varchar(255) NOT NULL,
  `price` int NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=16 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `ram_prices`
--

LOCK TABLES `ram_prices` WRITE;
/*!40000 ALTER TABLE `ram_prices` DISABLE KEYS */;
INSERT INTO `ram_prices` VALUES (1,'Corsair Dominator Platinum RGB DDR5 (32GB)',30000),(2,'Corsair Dominator Platinum RGB DDR5 (64GB)',60000),(3,'G.Skill Trident Z5 RGB DDR5 (32GB)',35000),(4,'G.Skill Trident Z5 RGB DDR5 (64GB)',70000),(5,'Kingston Fury Beast DDR5 (16GB)',15000),(6,'Kingston Fury Beast DDR5 (32GB)',30000),(7,'TeamGroup T-Force Delta RGB DDR5 (32GB)',32000),(8,'ADATA XPG Lancer RGB DDR5 (32GB)',32000),(9,'Corsair Vengeance RGB Pro DDR4 (16GB)',12000),(10,'Corsair Vengeance RGB Pro DDR4 (32GB)',24000),(11,'G.Skill Ripjaws V DDR4 (16GB)',12000),(12,'G.Skill Ripjaws V DDR4 (32GB)',24000),(13,'Crucial Ballistix DDR4 (16GB)',10000),(14,'HyperX Fury RGB DDR4 (16GB)',13000),(15,'TeamGroup T-Force Vulcan Z DDR4 (16GB)',8000);
/*!40000 ALTER TABLE `ram_prices` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `storage_models`
--

DROP TABLE IF EXISTS `storage_models`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `storage_models` (
  `id` int NOT NULL AUTO_INCREMENT,
  `model` varchar(255) NOT NULL,
  `price` int NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=17 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `storage_models`
--

LOCK TABLES `storage_models` WRITE;
/*!40000 ALTER TABLE `storage_models` DISABLE KEYS */;
INSERT INTO `storage_models` VALUES (1,'Samsung 990 Pro (1TB)',15000),(2,'Samsung 990 Pro (2TB)',28000),(3,'WD Black SN850X (500GB)',10000),(4,'WD Black SN850X (1TB)',15000),(5,'WD Black SN850X (2TB)',28000),(6,'Crucial T700 (1TB)',20000),(7,'Crucial T700 (2TB)',35000),(8,'Crucial T700 (4TB)',60000),(9,'Seagate BarraCuda Pro (2TB)',8000),(10,'Seagate BarraCuda Pro (4TB)',12000),(11,'WD Black (1TB)',7000),(12,'WD Black (2TB)',12000),(13,'WD Black (4TB)',18000),(14,'Toshiba X300 (4TB)',16000),(15,'Toshiba X300 (8TB)',25000),(16,'Toshiba X300 (16TB)',45000);
/*!40000 ALTER TABLE `storage_models` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2024-11-07 22:59:11
