The ProfileEntity collection class. This class represents the collection of all ProfileEntity objects that belong to the Profile.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbVAlignment>]\
    Autodesk.Civil.DatabaseServicesProfileEntityCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class ProfileEntityCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbVAlignment>],
	IEnumerable<ProfileEntity>
```

#### VB

```
Public NotInheritable Class ProfileEntityCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbVAlignment>]
	Implements IEnumerable(Of ProfileEntity)
```

#### C++

```
public ref class ProfileEntityCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbVAlignment>],
	IEnumerable<ProfileEntity^>
```

The ProfileEntityCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/583fefe3-7ec5-ceee-d047-fae60addd1c1.htm) | Gets the number of ProfileEntity objects in the collection. |
|  | [FirstEntity](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3b7ed400-7d43-86c3-4d64-a92921064038.htm) | Gets the ID of the first ProfileEntity in the collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b9f787cd-10b6-2ae9-a41d-b4999c9a55f9.htm) |  |
|  | [LastEntity](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/745a748a-826b-f781-3477-addf0563dd92.htm) | Gets the ID of the last ProfileEntity in the collection. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddFixedSymmetricParabolaByEntityEndAndThroughPoint(UInt32, Point2d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/abfb8e22-0290-15df-3dbc-d7fc8280e1f1.htm) | Creates a fixed Symmetric Parabola defined by the entity to attach to and pass-through point. |
|  | [AddFixedSymmetricParabolaByEntityEndAndThroughPoint(UInt32, Point3d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f8e9b714-445f-24fd-8243-62c8df518e90.htm) | **Obsolete.**  Creates a fixed Symmetric Parabola defined by the entity to attach to and pass-through point. |
|  | [AddFixedSymmetricParabolaByThreePoints(Point2d, Point2d, Point2d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6972e274-508e-44ec-b139-3225841b9eff.htm) | Creates a fixed Symmetric Parabola defined by 3 pass-through points. |
|  | [AddFixedSymmetricParabolaByThreePoints(Point3d, Point3d, Point3d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/53de4cf7-35dc-85a9-f6f9-210d8ba2ecdf.htm) | **Obsolete.**  Creates a fixed Symmetric Parabola defined by 3 pass-through points. |
|  | [AddFixedSymmetricParabolaByTwoPointsAndEndGrade(Point2d, Point2d, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c3d9d31e-514b-8214-4ebc-4bba7812d8c2.htm) | Creates a fixed Symmetric Parabola defined by 2 pass-through points and the grade at the end point. |
|  | [AddFixedSymmetricParabolaByTwoPointsAndEndGrade(Point3d, Point3d, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e8b51012-afa4-56b0-eb3e-fb162a9b7f4a.htm) | **Obsolete.**  Creates a fixed Symmetric Parabola defined by 2 pass-through points and the grade at the end point. |
|  | [AddFixedSymmetricParabolaByTwoPointsAndK(Point2d, Point2d, VerticalCurveType, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3f29c782-252e-ffd1-6aa6-9a43abcace0c.htm) | Creates a fixed Symmetric Parabola defined by 2 pass-through points and K value. |
|  | [AddFixedSymmetricParabolaByTwoPointsAndK(Point3d, Point3d, VerticalCurveType, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/613b7416-3076-281c-a665-2d9371c63066.htm) | **Obsolete.**  Creates a fixed Symmetric Parabola defined by 2 pass-through points and K value. |
|  | [AddFixedSymmetricParabolaByTwoPointsAndRadius(Point2d, Point2d, VerticalCurveType, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/977a0bcc-24b6-3907-7c81-5ba335134647.htm) | Creates a fixed Symmetric Parabola defined by 2 pass-through points and radius. |
|  | [AddFixedSymmetricParabolaByTwoPointsAndRadius(Point3d, Point3d, VerticalCurveType, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f3d0daca-2ef9-0a6f-f12d-d4cc75d1d778.htm) | **Obsolete.**  Creates a fixed Symmetric Parabola defined by 2 pass-through points and radius. |
|  | [AddFixedSymmetricParabolaByTwoPointsAndStartGrade(Point2d, Point2d, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/eddf2413-c9a8-c0dc-796c-1da257fa6f3f.htm) | Creates a fixed Symmetric Parabola defined by 2 pass-through points and the grade at the start point. |
|  | [AddFixedSymmetricParabolaByTwoPointsAndStartGrade(Point3d, Point3d, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/88db655c-4ba8-13c0-ae7a-65570a55f565.htm) | **Obsolete.**  Creates a fixed Symmetric Parabola defined by 2 pass-through points and the grade at the start point. |
|  | [AddFixedTangent(Point2d, Point2d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c7b30ae4-dbdd-bfe3-b98f-75bce278d547.htm) | Creates a fixed Tangent defined by 2 pass-through points. |
|  | [AddFixedTangent(Point3d, Point3d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b1228bbc-d612-8db0-cc58-8bcb9dbd33cc.htm) | **Obsolete.**  Creates a fixed Tangent defined by 2 pass-through points. |
|  | [AddFixedTangentWithPreviousEntity(UInt32, Point2d, Point2d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/01a29374-d6b6-9531-e0d9-b1bfca576715.htm) | Creates a fixed Tangent defined by 2 pass-through points and previous entity id. |
|  | [AddFixedTangentWithPreviousEntity(UInt32, Point3d, Point3d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9a86a1ad-ab99-ec76-46a7-695f6acac7e6.htm) | **Obsolete.**  Creates a fixed Tangent defined by 2 pass-through points and previous entity id. |
|  | [AddFloatingSymmetricParabolaByThroughPointAndGrade(UInt32, Point2d, Double, EntityAttachType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7d5545bd-0b07-d088-d12a-aaaa8c682faf.htm) | Creates a floating Symmetric Parabola defined by an entity to attach to, a pass-through point and the grade value at the end point. |
|  | [AddFloatingSymmetricParabolaByThroughPointAndGrade(UInt32, Point3d, Double, EntityAttachType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/157f7798-33e4-6fd8-5dc1-40f5554226f4.htm) | **Obsolete.**  Creates a floating Symmetric Parabola defined by an entity to attach to, a pass-through point and the grade value at the end point. |
|  | [AddFloatingSymmetricParabolaByThroughPointAndK(UInt32, Point2d, Double, EntityAttachType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b9e92aee-8ea8-f82e-6e35-30df7b7e9daf.htm) | Creates a floating Symmetric Parabola defined by an entity to attach to, a pass-through point and the K value. |
|  | [AddFloatingSymmetricParabolaByThroughPointAndK(UInt32, Point3d, Double, EntityAttachType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4e04b863-067d-7565-5546-a621b2f24dbe.htm) | **Obsolete.**  Creates a floating Symmetric Parabola defined by an entity to attach to, a pass-through point and the K value. |
|  | [AddFloatingSymmetricParabolaByThroughPointAndRadius(UInt32, Point2d, Double, EntityAttachType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8e4b951c-66dc-1eaf-0eef-1b2d8eaba3f3.htm) | Creates a floating Symmetric Parabola defined by an entity to attach to, a pass-through point and the radius value. |
|  | [AddFloatingSymmetricParabolaByThroughPointAndRadius(UInt32, Point3d, Double, EntityAttachType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ac8137df-f2ac-b9a1-18c8-3e82e29cb826.htm) | **Obsolete.**  Creates a floating Symmetric Parabola defined by an entity to attach to, a pass-through point and the radius value. |
|  | [AddFloatingTangent(UInt32, Point2d, EntityAttachType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/afb3b828-16d8-06aa-a7e6-a72ffced1030.htm) | Creates a floating Tangent defined by an entity and a pass-through point, whether to append or prepend to the specified entity is determined by the closest point to the passPoint. |
|  | [AddFloatingTangent(UInt32, Point3d, EntityAttachType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3f3ed211-2359-387f-75e3-edb8ee0d7b96.htm) | **Obsolete.**  Creates a floating Tangent defined by an entity and a pass-through point, whether to append or prepend to the specified entity is determined by the closest point to the passPoint. |
|  | [AddFreeAsymmetricParabolaByPVIAndLengths](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8c195e4f-d92f-0829-bf0a-b6038ec4b1b1.htm) | Creates a free Asymmetric Parabola constrained by a PVI and 2 parabola lengths. |
|  | [AddFreeCircularCurveByPVIAndLength](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b3b2a38e-900e-86f3-5441-d6438f9a0196.htm) | Creates a free Circular Curve constrained by a PVI and length. |
|  | [AddFreeCircularCurveByPVIAndRadius](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fee99593-3c87-5093-dec2-464e116b603f.htm) | Creates a free Circular Curve constrained by a PVI and radius. |
|  | [AddFreeCircularCurveByPVIAndThroughPoint(ProfilePVI, Point2d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/de59aa97-8adf-7699-8b85-4a90ecbcc782.htm) | Creates a free Circular Curve constrained by a PVI and a pass-through point. |
|  | [AddFreeCircularCurveByPVIAndThroughPoint(ProfilePVI, Point3d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fafeefb9-6497-7498-c423-5364dbd3bf30.htm) | **Obsolete.**  Creates a free Circular Curve constrained by a PVI and a pass-through point. |
|  | [AddFreeSymmetricParabolaByK](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/547f706b-5c81-d369-5325-65bbd82b3bc1.htm) | Creates a free Symmetric Parabola between two entities and the K value. |
|  | [AddFreeSymmetricParabolaByLength](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9324956a-58fd-2f16-4392-821f23a334b4.htm) | Creates a free Symmetric Parabola between two entities with the specified curve length. |
|  | [AddFreeSymmetricParabolaByPVIAndCurveLength](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4b25bac3-ddbf-8971-e241-bc7f7aeca0c4.htm) | Creates a free Symmetric Parabola constrained by a PVI and curve length. |
|  | [AddFreeSymmetricParabolaByPVIAndK](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/64077ff3-39be-cfb9-8309-ea73bd766166.htm) | Creates a free Symmetric Parabola constrained by a PVI and K value. |
|  | [AddFreeSymmetricParabolaByPVIAndThroughPoint(ProfilePVI, Point2d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/37ea262c-2c2e-7450-e678-4c2db74dd859.htm) | Creates a free Symmetric Parabola constrained by a PVI and a pass-through point. |
|  | [AddFreeSymmetricParabolaByPVIAndThroughPoint(ProfilePVI, Point3d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8a3b103e-42b5-f8c5-7183-ec35dd44003d.htm) | **Obsolete.**  Creates a free Symmetric Parabola constrained by a PVI and a pass-through point. |
|  | [AddFreeSymmetricParabolaByRadius](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/40eda59f-488c-f5b2-9ce2-d1b349a2c476.htm) | Creates a free Symmetric Parabola between two entities and the radius value. |
|  | [AddFreeTangent](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe049d94-6f62-5c3e-db24-b9c3d37d8436.htm) | Creates a free Tangent between two entities. |
|  | [Clear](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c6da0f31-7093-faa5-09e0-293831d1e0b4.htm) | Removes all Profile entities from the collection. |
|  | [EntityAtId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e6e6c29b-c0b4-8e21-1e82-a7c4e3a009cf.htm) | Returns the ProfileEntity specified by ID. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b8b798e2-2da7-1963-a9c2-5e2974fd1e9c.htm) | Implements the method declared in the IEnumerable<T> interface. This method returns an enumerator for this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bfc41b92-86c6-4532-b154-4510a0f5073e.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection. |
|  | [Remove](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f549e175-e121-ec75-dca2-5cac0b9c0098.htm) | Removes from the collection by the specified entity object. |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cf92325a-555a-febd-3dab-362f4eca81af.htm) | Removes from the collection by the specified index. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
