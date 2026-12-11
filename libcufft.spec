%global debug_package %{nil}
%global __strip /bin/true
%global _missing_build_ids_terminate_build 0
%global _build_id_links none
%global major_package_version 13-1

Name:           libcufft
Epoch:          2
Version:        12.5.0.65
Release:        1%{?dist}
Summary:        NVIDIA CUDA Fast Fourier Transform library (cuFFT) libraries
License:        CUDA Toolkit
URL:            https://developer.nvidia.com/cuda-toolkit
ExclusiveArch:  x86_64 aarch64

Source0:        https://developer.download.nvidia.com/compute/cuda/redist/%{name}/linux-x86_64/%{name}-linux-x86_64-%{version}-archive.tar.xz
Source1:        https://developer.download.nvidia.com/compute/cuda/redist/%{name}/linux-sbsa/%{name}-linux-sbsa-%{version}-archive.tar.xz
Source3:        cufft.pc
Source4:        cufftw.pc

Conflicts:      %{name}-%{major_package_version} < %{?epoch:%{epoch}:}%{version}-%{release}
# Drop in 11.7:
Provides:       cuda-cufft = %{?epoch:%{epoch}:}%{version}-%{release}
Obsoletes:      cuda-cufft < %{?epoch:%{epoch}:}%{version}-%{release}

%description
The NVIDIA CUDA Fast Fourier Transform libraries (cuFFT) provide a simple
interface for computing FFTs up to 10x faster.  By using hundreds of processor
cores inside NVIDIA GPUs, cuFFT delivers the floating‐point performance of a
GPU without having to develop your own custom GPU FFT implementation.

%package devel
Summary:        Development files for CUDA Fast Fourier Transform library (cuFFT)
Requires:       %{name}%{_isa} = %{?epoch:%{epoch}:}%{version}-%{release}
Conflicts:      %{name}-devel-%{major_package_version} < %{?epoch:%{epoch}:}%{version}
# Drop in 11.7:
Provides:       cuda-cufft-devel = %{?epoch:%{epoch}:}%{version}-%{release}
Obsoletes:      cuda-cufft-devel < %{?epoch:%{epoch}:}%{version}-%{release}

%description devel
This package provides development files for the NVIDIA CUDA Fast Fourier
Transform library (cuFFT) libraries.

%package static
Summary:        Static libraries for CUDA Fast Fourier Transform library (cuFFT)
Requires:       %{name}-devel%{_isa} = %{?epoch:%{epoch}:}%{version}-%{release}
# Drop in 11.7:
Provides:       cuda-cufft-static = %{?epoch:%{epoch}:}%{version}-%{release}
Obsoletes:      cuda-cufft-static < %{?epoch:%{epoch}:}%{version}-%{release}

%description static
This package contains static libraries for CUDA Fast Fourier Transform library
(cuFFT).

%prep
%ifarch x86_64
%setup -q -n %{name}-linux-x86_64-%{version}-archive
%endif

%ifarch aarch64
%setup -q -T -b 1 -n %{name}-linux-sbsa-%{version}-archive
%endif

%install
mkdir -p %{buildroot}%{_includedir}
mkdir -p %{buildroot}%{_libdir}
mkdir -p %{buildroot}%{_libdir}/pkgconfig/

cp -fr include/* %{buildroot}%{_includedir}/
cp -fr lib/lib* %{buildroot}%{_libdir}/
cp -fr %{SOURCE3} %{SOURCE4} %{buildroot}/%{_libdir}/pkgconfig/

# Set proper variables
sed -i \
    -e 's|CUDA_VERSION|%{version}|g' \
    -e 's|LIBDIR|%{_libdir}|g' \
    -e 's|INCLUDE_DIR|%{_includedir}|g' \
    %{buildroot}/%{_libdir}/pkgconfig/*.pc

%files
%license LICENSE
%{_libdir}/libcufft.so.*
%{_libdir}/libcufftw.so.*

%files devel
%{_includedir}/cudalibxt.h
%{_includedir}/cufft_device.h
%{_includedir}/cufft.h
%{_includedir}/cufftw.h
%{_includedir}/cufftXt.h
%{_libdir}/libcufft.so
%{_libdir}/libcufftw.so
%{_libdir}/pkgconfig/cufft.pc
%{_libdir}/pkgconfig/cufftw.pc

%files static
%{_libdir}/libcufft_static.a
%{_libdir}/libcufftw_static.a

%changelog
* Fri Dec 11 2026 Simone Caronni <negativo17@gmail.com> - 2:12.5.0.65-1
- Update to 12.5.0.65.

* Sat Nov 28 2026 Simone Caronni <negativo17@gmail.com> - 2:12.5.0.14-1
- Update to 12.5.0.14.

* Tue Sep 29 2026 Simone Caronni <negativo17@gmail.com> - 2:12.4.0.34-1
- Update to 12.4.0.34.

* Fri Aug 07 2026 Simone Caronni <negativo17@gmail.com> - 2:12.3.0.29-1
- Update to 12.3.0.29.

* Thu Mar 19 2026 Simone Caronni <negativo17@gmail.com> - 2:12.2.0.37-1
- Update to 12.2.0.37.

* Mon Feb 02 2026 Simone Caronni <negativo17@gmail.com> - 2:12.1.0.78-1
- Update to 12.1.0.78.

* Sun Oct 26 2025 Simone Caronni <negativo17@gmail.com> - 2:12.0.0.61-1
- Update to 12.0.0.61.

* Mon Aug 25 2025 Simone Caronni <negativo17@gmail.com> - 2:12.0.0.15-1
- Update to 12.0.0.15.

* Fri Feb 07 2025 Simone Caronni <negativo17@gmail.com> - 2:11.3.3.41-1
- Update to 11.3.3.41.

* Fri Dec 13 2024 Simone Caronni <negativo17@gmail.com> - 2:11.3.0.4-1
- Update to 11.3.0.4.

* Thu Sep 19 2024 Simone Caronni <negativo17@gmail.com> - 2:11.2.6.59-1
- Update to 11.2.6.59.

* Thu Jul 11 2024 Simone Caronni <negativo17@gmail.com> - 2:11.2.3.61-1
- Update to 11.2.3.61.

* Tue Mar 12 2024 Simone Caronni <negativo17@gmail.com> - 2:11.2.0.44-1
- Update to 11.2.0.44.

* Tue Mar 12 2024 Simone Caronni <negativo17@gmail.com> - 2:11.0.12.1-2
- Drop ppc64le.

* Tue Nov 28 2023 Simone Caronni <negativo17@gmail.com> - 2:11.0.12.1-1
- Update to 11.0.12.1.

* Thu Sep 28 2023 Simone Caronni <negativo17@gmail.com> - 2:11.0.8.103-1
- Update to 11.0.8.103.

* Tue Jul 11 2023 Simone Caronni <negativo17@gmail.com> - 2:11.0.8.15-1
- Update to 11.0.8.15.

* Thu Jun 08 2023 Simone Caronni <negativo17@gmail.com> - 2:11.0.2.54-1
- Update to 11.0.2.54.

* Tue Apr 11 2023 Simone Caronni <negativo17@gmail.com> - 2:11.0.2.4-1
- Update to 11.0.2.4.

* Sat Feb 25 2023 Simone Caronni <negativo17@gmail.com> - 2:11.0.1.95-1
- Update to 11.0.1.95.

* Tue Dec 13 2022 Simone Caronni <negativo17@gmail.com> - 2:11.0.0.21-1
- Update to 11.0.0.21.

* Fri Nov 11 2022 Simone Caronni <negativo17@gmail.com> - 2:10.9.0.58-1
- Update to 10.9.0.58.
- Use aarch64 archive in place of sbsa.

* Sun Sep 04 2022 Simone Caronni <negativo17@gmail.com> - 2:10.7.2.91-1
- Update to 10.7.2.91.

* Thu Jun 23 2022 Simone Caronni <negativo17@gmail.com> - 2:10.7.2.50-1
- Update to 10.7.2.50.

* Thu Mar 31 2022 Simone Caronni <negativo17@gmail.com> - 2:10.7.2.124-1
- Update to 10.7.2.124 (CUDA 11.6.2).

* Tue Mar 08 2022 Simone Caronni <negativo17@gmail.com> - 2:10.7.1.112-1
- Update to 10.7.1.112 (CUDA 11.6.1).

* Wed Jan 26 2022 Simone Caronni <negativo17@gmail.com> - 2:10.7.0.55-1
- First build with the new tarball components.

