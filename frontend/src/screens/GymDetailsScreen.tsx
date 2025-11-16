/**
 * Gym Details Screen
 */
import React, { useState, useEffect } from 'react';
import {
  View,
  Text,
  ScrollView,
  TouchableOpacity,
  StyleSheet,
  ActivityIndicator,
  Image,
  Alert,
} from 'react-native';
import { useRoute, useNavigation, RouteProp } from '@react-navigation/native';
import { NativeStackNavigationProp } from '@react-navigation/native-stack';
import { Colors } from '../constants/colors';
import { RootStackParamList, Gym, Equipment, Amenity, BookingType } from '../types';
import apiService from '../services/api';
import { API_ENDPOINTS } from '../constants/api';

type GymDetailsScreenRouteProp = RouteProp<RootStackParamList, 'GymDetails'>;
type GymDetailsScreenNavigationProp = NativeStackNavigationProp<RootStackParamList, 'GymDetails'>;

export default function GymDetailsScreen() {
  const route = useRoute<GymDetailsScreenRouteProp>();
  const navigation = useNavigation<GymDetailsScreenNavigationProp>();
  const { gymId } = route.params;

  const [gym, setGym] = useState<Gym | null>(null);
  const [equipment, setEquipment] = useState<Equipment[]>([]);
  const [amenities, setAmenities] = useState<Amenity[]>([]);
  const [loading, setLoading] = useState(true);
  const [selectedTab, setSelectedTab] = useState<'Cardio' | 'Strength'>('Cardio');

  useEffect(() => {
    fetchGymDetails();
  }, []);

  const fetchGymDetails = async () => {
    try {
      setLoading(true);
      const [gymRes, equipRes, amenRes] = await Promise.all([
        apiService.get(API_ENDPOINTS.GET_GYM(gymId)),
        apiService.get(API_ENDPOINTS.GET_GYM_EQUIPMENT(gymId)),
        apiService.get(API_ENDPOINTS.GET_GYM_AMENITIES(gymId)),
      ]);

      setGym(gymRes.data);
      setEquipment(equipRes.data);
      setAmenities(amenRes.data);
    } catch (error) {
      console.error('Error fetching gym details:', error);
    } finally {
      setLoading(false);
    }
  };

  const filteredEquipment = equipment.filter(
    (item) => item.category === selectedTab
  );

  if (loading || !gym) {
    return (
      <View style={styles.loadingContainer}>
        <ActivityIndicator size="large" color={Colors.primary} />
      </View>
    );
  }

  return (
    <View style={styles.container}>
      <ScrollView showsVerticalScrollIndicator={false}>
        {/* Gym images */}
        <View style={styles.imageContainer}>
          {gym.images && gym.images.length > 0 ? (
            <Image
              source={{ uri: gym.images[0] }}
              style={styles.image}
              resizeMode="cover"
            />
          ) : (
            <View style={styles.imagePlaceholder} />
          )}
          <TouchableOpacity style={styles.favoriteButton}>
            <Text style={styles.favoriteIcon}>♡</Text>
          </TouchableOpacity>
        </View>

        {/* Gym info */}
        <View style={styles.infoContainer}>
          <Text style={styles.gymName}>{gym.name}</Text>
          <Text style={styles.gymAddress}>{gym.address} | 0.5 km</Text>
          <View style={styles.ratingContainer}>
            <Text style={styles.rating}>★ {gym.rating}</Text>
            <Text style={styles.reviewCount}>({gym.reviewCount}+)</Text>
          </View>
          <TouchableOpacity style={styles.mapsButton}>
            <Text style={styles.mapsButtonText}>📍 View in Maps</Text>
          </TouchableOpacity>
        </View>

        {/* Equipment section */}
        <View style={styles.section}>
          <Text style={styles.sectionTitle}>Equipments</Text>
          <View style={styles.tabContainer}>
            <TouchableOpacity
              style={[
                styles.tab,
                selectedTab === 'Cardio' && styles.tabActive,
              ]}
              onPress={() => setSelectedTab('Cardio')}
            >
              <Text
                style={[
                  styles.tabText,
                  selectedTab === 'Cardio' && styles.tabTextActive,
                ]}
              >
                Cardio
              </Text>
            </TouchableOpacity>
            <TouchableOpacity
              style={[
                styles.tab,
                selectedTab === 'Strength' && styles.tabActive,
              ]}
              onPress={() => setSelectedTab('Strength')}
            >
              <Text
                style={[
                  styles.tabText,
                  selectedTab === 'Strength' && styles.tabTextActive,
                ]}
              >
                Strength
              </Text>
            </TouchableOpacity>
          </View>
          {filteredEquipment.slice(0, 5).map((item) => (
            <Text key={item.id} style={styles.listItem}>
              • {item.name}
            </Text>
          ))}
          <TouchableOpacity style={styles.viewAllButton}>
            <Text style={styles.viewAllText}>View all equipments</Text>
          </TouchableOpacity>
        </View>

        {/* Amenities section */}
        <View style={styles.section}>
          <Text style={styles.sectionTitle}>Amenities</Text>
          {amenities.slice(0, 6).map((item) => (
            <Text key={item.id} style={styles.listItem}>
              • {item.name}
            </Text>
          ))}
          <TouchableOpacity style={styles.viewAllButton}>
            <Text style={styles.viewAllText}>View all amenities</Text>
          </TouchableOpacity>
        </View>

        {/* Description */}
        {gym.description && (
          <View style={styles.section}>
            <Text style={styles.sectionTitle}>About</Text>
            <Text style={styles.description}>{gym.description}</Text>
          </View>
        )}

        <View style={{ height: 100 }} />
      </ScrollView>

      {/* Book button */}
      <View style={styles.footer}>
        <TouchableOpacity
          style={styles.bookButton}
          onPress={() => {
            Alert.alert(
              'Select Training Type',
              'Choose your training preference',
              [
                {
                  text: 'Self Training',
                  onPress: () => navigation.navigate('Booking', {
                    gymId: gym.id,
                    bookingType: BookingType.SelfTraining
                  }),
                },
                {
                  text: 'Personal Training',
                  onPress: () => navigation.navigate('Booking', {
                    gymId: gym.id,
                    bookingType: BookingType.PersonalTraining
                  }),
                },
                {
                  text: 'Cancel',
                  style: 'cancel',
                },
              ]
            );
          }}
        >
          <Text style={styles.bookButtonText}>Book a Slot</Text>
        </TouchableOpacity>
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: Colors.white,
  },
  loadingContainer: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
  },
  imageContainer: {
    position: 'relative',
  },
  image: {
    width: '100%',
    height: 250,
  },
  imagePlaceholder: {
    width: '100%',
    height: 250,
    backgroundColor: Colors.lightGray,
  },
  favoriteButton: {
    position: 'absolute',
    top: 16,
    right: 16,
    backgroundColor: Colors.white,
    width: 40,
    height: 40,
    borderRadius: 20,
    justifyContent: 'center',
    alignItems: 'center',
  },
  favoriteIcon: {
    fontSize: 24,
    color: Colors.error,
  },
  infoContainer: {
    padding: 16,
    borderBottomWidth: 1,
    borderBottomColor: Colors.border,
  },
  gymName: {
    fontSize: 24,
    fontWeight: 'bold',
    color: Colors.black,
    marginBottom: 4,
  },
  gymAddress: {
    fontSize: 14,
    color: Colors.textSecondary,
    marginBottom: 8,
  },
  ratingContainer: {
    flexDirection: 'row',
    alignItems: 'center',
    marginBottom: 12,
  },
  rating: {
    fontSize: 14,
    fontWeight: '600',
    color: Colors.black,
    marginRight: 4,
  },
  reviewCount: {
    fontSize: 14,
    color: Colors.textSecondary,
  },
  mapsButton: {
    paddingVertical: 8,
  },
  mapsButtonText: {
    fontSize: 14,
    color: Colors.primary,
    fontWeight: '600',
  },
  section: {
    padding: 16,
    borderBottomWidth: 1,
    borderBottomColor: Colors.border,
  },
  sectionTitle: {
    fontSize: 18,
    fontWeight: 'bold',
    color: Colors.black,
    marginBottom: 12,
  },
  tabContainer: {
    flexDirection: 'row',
    marginBottom: 16,
  },
  tab: {
    paddingVertical: 8,
    paddingHorizontal: 16,
    marginRight: 12,
    borderBottomWidth: 2,
    borderBottomColor: Colors.transparent,
  },
  tabActive: {
    borderBottomColor: Colors.primary,
  },
  tabText: {
    fontSize: 16,
    color: Colors.textSecondary,
  },
  tabTextActive: {
    color: Colors.primary,
    fontWeight: '600',
  },
  listItem: {
    fontSize: 16,
    color: Colors.textPrimary,
    marginBottom: 8,
    lineHeight: 24,
  },
  viewAllButton: {
    marginTop: 8,
    paddingVertical: 12,
    paddingHorizontal: 24,
    borderWidth: 2,
    borderColor: Colors.primary,
    borderRadius: 20,
    alignSelf: 'center',
  },
  viewAllText: {
    fontSize: 14,
    color: Colors.primary,
    fontWeight: '600',
  },
  description: {
    fontSize: 14,
    color: Colors.textSecondary,
    lineHeight: 20,
  },
  footer: {
    position: 'absolute',
    bottom: 0,
    left: 0,
    right: 0,
    backgroundColor: Colors.white,
    padding: 16,
    borderTopWidth: 1,
    borderTopColor: Colors.border,
  },
  bookButton: {
    backgroundColor: Colors.primary,
    paddingVertical: 16,
    borderRadius: 25,
    alignItems: 'center',
  },
  bookButtonText: {
    color: Colors.white,
    fontSize: 18,
    fontWeight: 'bold',
  },
});
