/**
 * Booking Screen - Slot selection and booking
 */
import React, { useState, useEffect } from 'react';
import {
  View,
  Text,
  TouchableOpacity,
  StyleSheet,
  ScrollView,
  ActivityIndicator,
  Alert,
} from 'react-native';
import { useRoute, useNavigation, RouteProp } from '@react-navigation/native';
import { NativeStackNavigationProp } from '@react-navigation/native-stack';
import { Colors } from '../constants/colors';
import { RootStackParamList, Slot, BookingType } from '../types';
import apiService from '../services/api';
import { API_ENDPOINTS } from '../constants/api';

type BookingScreenRouteProp = RouteProp<RootStackParamList, 'Booking'>;
type BookingScreenNavigationProp = NativeStackNavigationProp<RootStackParamList, 'Booking'>;

export default function BookingScreen() {
  const route = useRoute<BookingScreenRouteProp>();
  const navigation = useNavigation<BookingScreenNavigationProp>();
  const { gymId, bookingType } = route.params;

  const [slots, setSlots] = useState<Slot[]>([]);
  const [loading, setLoading] = useState(true);
  const [selectedSlot, setSelectedSlot] = useState<Slot | null>(null);
  const [bookingLoading, setBookingLoading] = useState(false);

  useEffect(() => {
    fetchSlots();
  }, []);

  const fetchSlots = async () => {
    try {
      setLoading(true);
      const response = await apiService.get(API_ENDPOINTS.GET_GYM_SLOTS(gymId));
      setSlots(response.data);
    } catch (error) {
      console.error('Error fetching slots:', error);
      Alert.alert('Error', 'Failed to load slots');
    } finally {
      setLoading(false);
    }
  };

  const handleBookSlot = async () => {
    if (!selectedSlot) {
      Alert.alert('Error', 'Please select a slot');
      return;
    }

    try {
      setBookingLoading(true);
      const response = await apiService.post(API_ENDPOINTS.CREATE_BOOKING, {
        gym_id: gymId,
        slot_id: selectedSlot.id,
        booking_type: bookingType,
        quantity: 1,
      });

      Alert.alert('Success', 'Booking created successfully!', [
        {
          text: 'OK',
          onPress: () => navigation.navigate('Home'),
        },
      ]);
    } catch (error: any) {
      console.error('Error creating booking:', error);
      Alert.alert('Error', error.response?.data?.detail || 'Failed to create booking');
    } finally {
      setBookingLoading(false);
    }
  };

  if (loading) {
    return (
      <View style={styles.loadingContainer}>
        <ActivityIndicator size="large" color={Colors.primary} />
      </View>
    );
  }

  return (
    <View style={styles.container}>
      <ScrollView style={styles.scrollView}>
        <Text style={styles.title}>
          Select a {bookingType === BookingType.SelfTraining ? 'Self Training' : 'Personal Training'} Slot
        </Text>

        {slots.length === 0 ? (
          <View style={styles.emptyState}>
            <Text style={styles.emptyText}>No slots available</Text>
          </View>
        ) : (
          slots.map((slot) => (
            <TouchableOpacity
              key={slot.id}
              style={[
                styles.slotCard,
                selectedSlot?.id === slot.id && styles.slotCardSelected,
                !slot.is_available && styles.slotCardDisabled,
              ]}
              onPress={() => slot.is_available && setSelectedSlot(slot)}
              disabled={!slot.is_available}
            >
              <View style={styles.slotHeader}>
                <Text style={styles.slotDate}>{new Date(slot.date).toDateString()}</Text>
                <Text style={[styles.slotStatus, !slot.is_available && styles.slotStatusUnavailable]}>
                  {slot.is_available ? `${slot.available_slots} spots left` : 'Full'}
                </Text>
              </View>
              <Text style={styles.slotTime}>
                {slot.start_time} - {slot.end_time}
              </Text>
              <Text style={styles.slotPrice}>
                ₹{bookingType === BookingType.SelfTraining ? slot.price_self_training : slot.price_personal_training}
              </Text>
            </TouchableOpacity>
          ))
        )}
      </ScrollView>

      {selectedSlot && (
        <View style={styles.footer}>
          <TouchableOpacity
            style={[styles.bookButton, bookingLoading && styles.bookButtonDisabled]}
            onPress={handleBookSlot}
            disabled={bookingLoading}
          >
            {bookingLoading ? (
              <ActivityIndicator color={Colors.white} />
            ) : (
              <Text style={styles.bookButtonText}>
                Book Slot - ₹
                {bookingType === BookingType.SelfTraining
                  ? selectedSlot.price_self_training
                  : selectedSlot.price_personal_training}
              </Text>
            )}
          </TouchableOpacity>
        </View>
      )}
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
  scrollView: {
    flex: 1,
    padding: 16,
  },
  title: {
    fontSize: 20,
    fontWeight: 'bold',
    color: Colors.black,
    marginBottom: 16,
  },
  emptyState: {
    padding: 40,
    alignItems: 'center',
  },
  emptyText: {
    fontSize: 16,
    color: Colors.textSecondary,
  },
  slotCard: {
    backgroundColor: Colors.white,
    borderRadius: 12,
    padding: 16,
    marginBottom: 12,
    borderWidth: 2,
    borderColor: Colors.lightGray,
    shadowColor: '#000',
    shadowOffset: { width: 0, height: 1 },
    shadowOpacity: 0.1,
    shadowRadius: 2,
    elevation: 2,
  },
  slotCardSelected: {
    borderColor: Colors.primary,
    backgroundColor: '#FFF5E6',
  },
  slotCardDisabled: {
    opacity: 0.5,
  },
  slotHeader: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    marginBottom: 8,
  },
  slotDate: {
    fontSize: 16,
    fontWeight: '600',
    color: Colors.black,
  },
  slotStatus: {
    fontSize: 14,
    color: Colors.primary,
    fontWeight: '600',
  },
  slotStatusUnavailable: {
    color: Colors.error,
  },
  slotTime: {
    fontSize: 16,
    color: Colors.textPrimary,
    marginBottom: 8,
  },
  slotPrice: {
    fontSize: 18,
    fontWeight: 'bold',
    color: Colors.primary,
  },
  footer: {
    padding: 16,
    borderTopWidth: 1,
    borderTopColor: Colors.border,
    backgroundColor: Colors.white,
  },
  bookButton: {
    backgroundColor: Colors.primary,
    paddingVertical: 16,
    borderRadius: 25,
    alignItems: 'center',
  },
  bookButtonDisabled: {
    opacity: 0.6,
  },
  bookButtonText: {
    color: Colors.white,
    fontSize: 18,
    fontWeight: 'bold',
  },
});
