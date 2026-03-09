The ProfilePVI collection class represents the collection of all ProfilePVI objects that belong to a Profile.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbVAlignment>]\
    Autodesk.Civil.DatabaseServicesProfilePVICollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class ProfilePVICollection : [T:Autodesk.Civil.CivilWrapper<AeccDbVAlignment>],
	IEnumerable<ProfilePVI>
```

#### VB

```
Public NotInheritable Class ProfilePVICollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbVAlignment>]
	Implements IEnumerable(Of ProfilePVI)
```

#### C++

```
public ref class ProfilePVICollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbVAlignment>],
	IEnumerable<ProfilePVI^>
```

The ProfilePVICollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d80463b4-6adc-5d6a-4db5-62c714791c18.htm) | Gets the number of ProfilePVI objects in the collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5a77da18-2e74-43c6-76df-e39297258687.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddPVI](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/dd4274b5-a665-eb50-89f3-1db8f249701c.htm) | Adds an Autodesk.Civil.DatabaseServices.ProfilePVI with a type of ProfileEntityType.Tangent to the collection. |
|  | [AddPVIArc](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/faabc964-c701-d18d-f3a2-8f7cac16619f.htm) | Adds an Autodesk.Civil.DatabaseServices.ProfilePVI with a type of ProfileEntityType.Circular to the collection. |
|  | [AddPVIAsymParabola](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/083d864a-40a9-a18b-5e98-2706d0a602d8.htm) | Adds an Autodesk.Civil.DatabaseServices.ProfilePVI with a type of ProfileEntityType.ParabolaAsymmetric to the collection. |
|  | [AddPVISymParabola](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/777933fb-4ab2-b0a2-12e0-03486c05cd7a.htm) | Adds an Autodesk.Civil.DatabaseServices.ProfilePVI with a type of ProfileEntityType.ParabolaSymmetric to the collection. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/31f27b48-cf8d-4249-0c16-4cbaf1546a0d.htm) | Implements the method declared in the IEnumerable<T> interface. This method returns an enumerator for this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9cf73041-205b-1a7d-5fc5-84b5381fea69.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection. |
|  | [GetPVIAt](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e72cf464-9a5c-6bac-e452-5dbb96bcd16c.htm) | Gets the PVI in the collection closest to the given station and elevation. |
|  | [Remove](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8e046c86-0b72-a146-f43d-552d008e6ff8.htm) | Removes a specific profile PVI from the collection. |
|  | [RemoveAt(Int32)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/23d7a227-7069-e7f3-88dc-80dd7a574236.htm) | Removes the specified PVI from this profile. |
|  | [RemoveAt(Double, Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/29d678be-6cbe-6ff0-cd8a-32274c9ca088.htm) | Removes the profile PVI from the collection closest to the given station and elevation. |

## Remarks

The ProfilePVI object is invalid when there is only one ProfilePVI object in the collection.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
