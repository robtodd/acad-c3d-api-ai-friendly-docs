This class encapsulates a collection of CogoPoint objects.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesCogoPointCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class CogoPointCollection : IEnumerable<ObjectId>
```

#### VB

```
Public NotInheritable Class CogoPointCollection
	Implements IEnumerable(Of ObjectId)
```

#### C++

```
public ref class CogoPointCollection sealed : IEnumerable<ObjectId>
```

The CogoPointCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7158edab-a99a-ab2e-ad36-592658d0e4ca.htm) | Gets the count of CogoPoint objects in the collection. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add(Point3d, Boolean)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2e5f4841-980d-d7d5-0b56-5f4e9d222904.htm) | Adds a new CogoPoint at the given location. |
|  | [Add(Point3dCollection, Boolean)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b5011ea9-7a60-9513-40b7-29e9bb8099fb.htm) | Adds new CogoPoints at the given locations. |
|  | [Add(Point3d, String, Boolean)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/318dd9e8-003c-2e5c-9b82-9851ba8abe1c.htm) | Adds a new CogoPoint at the given location with the specified description information. |
|  | [Add(Point3dCollection, String, Boolean)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8a7a5e83-2c53-34f7-c9e2-36e9ae8e3ce1.htm) | Adds new CogoPoints at the given locations with the given description information. |
|  | [Add(Point3d, String, Boolean, Boolean, Boolean)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/91c7c61b-892a-e864-1dd1-d0dabb46c03b.htm) | Adds a new CogoPoint at the given location with the specified description information, optionally using a DescriptionKey. |
|  | [Add(Point3dCollection, String, Boolean, Boolean, Boolean)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d6603024-a20a-9831-1fb8-029e6c8dfa53.htm) | Adds new CogoPoints at the given locations with the given description information, optionally using a DescriptionKey. |
|  | [Clear](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/31e7384a-f175-e7f2-a095-f496f0b3239d.htm) | Removes all CogoPoints from the collection. |
|  | [Contains](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/74ed714e-f112-00db-b0ea-f4fa593d29bd.htm) | Determines whether the collection contains a CogoPoint with the given pointNumber. |
|  | [ExportPoints(String, PointFileFormat)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8de2f1a0-4b45-e82f-4099-8ceedec884dd.htm) | Exports points to a point file. |
|  | [ExportPoints(String, PointFileFormat, ObjectId)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/69b6e123-e45b-a8b1-a710-0be439c09164.htm) | Exports points in the specified PointGroup to a point file. |
|  | [ExportPoints(String, PointFileFormat, Boolean, Boolean, Boolean)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/edefc1a4-383f-48ab-701c-8a87d618ab80.htm) | Exports points to a point file with advanced options. |
|  | [ExportPoints(String, PointFileFormat, Boolean, Boolean, Boolean, ObjectId)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2a00a838-7494-7647-6f12-a0df8f1f3443.htm) | Exports points in specified PointGroup to a point file with advanced options. |
|  | [GetCogoPoints](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/01ce83c0-f15e-9e4f-8ac5-a89ba17f2d24.htm) | Gets the CogoPointCollection object containing all the CogoPoints in a drawing. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f5b4b43c-75e2-5a53-3053-e3e76ef7693a.htm) | Implements the method declared in the IEnumerable<T> interface. This method returns an enumerator that can be used to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b52c342d-3b6c-aa9e-4503-b250339030ec.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator that can be used to enumerate this collection. |
|  | [GetPointByPointNumber](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ffbb2513-0b11-ebd9-46b3-e6f845c3183c.htm) | Gets the ObjectId of a CogoPoint by a given pointNumber. |
|  | [ImportPoints(String, PointFileFormat)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/50195d16-5ae1-99b6-8d84-5d005a040006.htm) | Imports points from a point file. |
|  | [ImportPoints(String, PointFileFormat, ObjectId)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6c8517e7-03d9-8d1e-9d95-fcdefd7c5f01.htm) | Imports points from a point file to an existing PointGroup. |
|  | [ImportPoints(String, PointFileFormat, Boolean, Boolean, Boolean)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/09902068-d9d6-9eb2-e5c9-d30bc678f530.htm) | Imports points from a point file with advanced options. |
|  | [ImportPoints(String, PointFileFormat, Boolean, Boolean, Boolean, ObjectId)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8949fba8-ca4b-e224-19f1-da47e49260a1.htm) | Imports points from a point file to an existing PointGroup with advanced options. |
|  | [Remove(ObjectId)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/805d5929-eff0-1a66-aab2-82def7c4237a.htm) | Removes the specified CogoPoint from the collection. |
|  | [Remove(UInt32)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4294d7a8-c8ea-2b11-eccb-43cce1ced30c.htm) | Removes the CogoPoint with the given pointNumber from the collection. |
|  | [SetDescriptionFormat(IEnumerableObjectId, IEnumerableString)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6255aefb-2e18-d5ec-f7fb-d08f47bc0b1f.htm) | Sets the DescriptionFormat property for multiple CogoPoints with different values. |
|  | [SetDescriptionFormat(IEnumerableObjectId, String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6f39ba8f-e8ea-9a35-dabb-f2fc046aa562.htm) | Sets the DescriptionFormat property for multiple CogoPoints with the same value. |
|  | [SetDescriptionFormat(ObjectId, String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4b62ccfb-a3a4-6289-a0c3-f6c988f5796c.htm) | Sets the DescriptionFormat property for a single CogoPoint. |
|  | [SetEasting(IEnumerableObjectId, IEnumerableDouble)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6048a80e-f80b-b43d-101c-6f240d3241af.htm) | Sets the Easting property for multiple CogoPoints with different values. |
|  | [SetEasting(IEnumerableObjectId, Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/eebb92a4-e1bb-92dd-4b93-3322c8aa5074.htm) | Sets the Easting property for multiple CogoPoints with the same value. |
|  | [SetEasting(ObjectId, Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/85ca1a6b-2a84-407b-87fb-ff910dc4326f.htm) | Sets the Easting property for a single CogoPoint. |
|  | [SetElevation(IEnumerableObjectId, IEnumerableDouble)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3a864f15-0d1b-6cd4-5977-ecdf4637b961.htm) | Sets the elevation for multiple CogoPoints with different elevation values. |
|  | [SetElevation(IEnumerableObjectId, Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/cfe49fe8-16d9-1829-dda9-b97eb5e82a9d.htm) | Sets Elevation for multiple CogoPoints with the same elevation. |
|  | [SetElevation(ObjectId, Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/940692f0-7033-82ca-3d99-cb8a7689f7d8.htm) | Sets Elevation for a single CogoPoint. |
|  | [SetElevationByOffset(IEnumerableObjectId, IEnumerableDouble)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6d839966-5ea8-0e83-b5d3-5f613945bccf.htm) | Sets Elevation for multiple CogoPoints with different elevation values. |
|  | [SetElevationByOffset(IEnumerableObjectId, Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/dc281df3-5b31-2cb9-b060-381b327c1c4c.htm) | Sets the elevation for multiple CogoPoints with the same elevation using an offset value. |
|  | [SetElevationByOffset(ObjectId, Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f06970d3-3fe9-27e5-191a-cf32ce5debba.htm) | Sets the elevation for a single CogoPoint using an offset value. |
|  | [SetElevationBySurface(IEnumerableObjectId, ObjectId)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ce5771f5-ea07-8ea5-94f5-ae2605d7920a.htm) | Sets the elevation for multiple CogoPoints with elevation values obtained from a specified surface. |
|  | [SetElevationBySurface(ObjectId, ObjectId)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2f371620-ca62-0491-5eeb-f131263c218b.htm) | Sets the elevation for a single CogoPoint with the elevation obtained from a specified surface. |
|  | [SetIsLocked(IEnumerableObjectId, Boolean)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/422f7161-a13c-f1d9-1d7d-f6c71bfd7137.htm) | Sets the IsLocked property for multiple CogoPoints with the same value. |
|  | [SetIsLocked(IEnumerableObjectId, IEnumerableBoolean)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9538fbf3-0d71-af60-9370-fe7cceb6dc90.htm) | Sets IsLocked for multiple CogoPoints with different values. |
|  | [SetIsLocked(ObjectId, Boolean)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/10082521-dfe8-9a7c-bd64-4557be59dd0c.htm) | Sets the IsLocked property for a single CogoPoint. |
|  | [SetLabelRotation(IEnumerableObjectId, IEnumerableDouble)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/da7c6455-545b-e970-c54b-0770a37155c4.htm) | Sets the LabelRotation property for multiple CogoPoints with different values. |
|  | [SetLabelRotation(IEnumerableObjectId, Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b3f831ba-0cfb-c265-6578-b7a1f1d3a1e8.htm) | Sets the LabelRotation property for multiple CogoPoints with the same value. |
|  | [SetLabelRotation(ObjectId, Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3fa4cb2d-9535-a0f7-b765-96f21d00c9c0.htm) | Sets the LabelRotation property for a single CogoPoint. |
|  | [SetLabelStyleId(IEnumerableObjectId, ObjectId)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/79ee7e50-d1c2-5bb1-2b1d-49ebd6fc74e3.htm) | Sets the LabelStyleId for multiple CogoPoints with the same style. |
|  | [SetLabelStyleId(IEnumerableObjectId, IEnumerableObjectId)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/aeb919f8-6503-b7f3-5af3-1fb3e375e608.htm) | Sets the LabelStyleId for multiple CogoPoints with different styles. |
|  | [SetLabelStyleId(ObjectId, ObjectId)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e0afe2c5-8866-62b1-0fe7-4de74245f0d0.htm) | Sets the LabelStyleId for a single CogoPoint. |
|  | [SetMarkerRotation(IEnumerableObjectId, IEnumerableDouble)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/606a7958-0d38-57a3-87dd-08efcdb73d38.htm) | Sets the MarkerRotation property for multiple CogoPoints with different values. |
|  | [SetMarkerRotation(IEnumerableObjectId, Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8f1ad007-3530-f6e2-7920-3426c6b4358f.htm) | Sets the MarkerRotation property for multiple CogoPoints with the same value. |
|  | [SetMarkerRotation(ObjectId, Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f0d6c33d-fba6-bb5b-ea7a-64198aed90b6.htm) | Sets the MarkerRotation property for a single CogoPoint. |
|  | [SetNorthing(IEnumerableObjectId, IEnumerableDouble)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e7e1d59f-193f-5e0c-f519-25bc9ac88853.htm) | Sets the Northing property for multiple CogoPoints with different values. |
|  | [SetNorthing(IEnumerableObjectId, Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d53c3be7-5ac7-ffe7-1f17-db1650373d1f.htm) | Sets the Northing property for multiple CogoPoints with the same value. |
|  | [SetNorthing(ObjectId, Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d47eb6c6-5ec5-f263-1607-bb3d90052bd7.htm) | Sets the Northing property for a single CogoPoint. |
|  | [SetPointName(IEnumerableObjectId, IEnumerableString)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/278f9bea-feb5-e76b-2e3f-ca3e52fb8885.htm) | Sets the PointName property for multiple CogoPoints with different values. |
|  | [SetPointName(ObjectId, String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7dfc57d7-da4e-f2df-5173-a41a693e66c7.htm) | Sets the PointName property for a single CogoPoint. |
|  | [SetPointNumber(IEnumerableObjectId, Int32)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a68e8d23-43b6-c529-1de9-fbc7c0fe9ea5.htm) | Sets the PointNumber for multiple CogoPoints with different values. |
|  | [SetPointNumber(ObjectId, UInt32)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/967dc5e8-6fde-c24f-a65b-93b6e358243d.htm) | Sets the PointNumber for a single CogoPoint. |
|  | [SetRawDescription(IEnumerableObjectId, IEnumerableString)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/df5fea72-9414-0ad5-74c0-8028de70dfa5.htm) | Sets the RawDescription property for multiple CogoPoints with different RawDescription values. |
|  | [SetRawDescription(IEnumerableObjectId, String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/73c09ae7-7b6f-a16a-6ba7-fea5693596ea.htm) | Sets the RawDescription property for multiple CogoPoints with a single RawDescription value. |
|  | [SetRawDescription(ObjectId, String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ffbda542-103c-3dfd-e189-e521339c98db.htm) | Sets the RawDescription property for a single CogoPoint. |
|  | [SetScaleXY(IEnumerableObjectId, IEnumerableDouble)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d60457fb-cd43-ba74-52fc-fccb91121077.htm) | Sets ScaleXY for multiple CogoPoints with different values. |
|  | [SetScaleXY(IEnumerableObjectId, Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/67bde4ef-3b5b-f32f-5d00-549dbb0a5b10.htm) | Sets the ScaleXY property for multiple CogoPoints with the same value. |
|  | [SetScaleXY(ObjectId, Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/54f14e7c-a67c-699f-7c89-0e9076b59416.htm) | Sets the ScaleXY property for a single CogoPoint. |
|  | [SetScaleZ(IEnumerableObjectId, IEnumerableDouble)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f482ebae-cd85-4a51-6835-4018c58d2d6a.htm) | Sets ScaleZ for multiple CogoPoints with different values. |
|  | [SetScaleZ(IEnumerableObjectId, Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7720e5c1-5ab4-0b55-bf8a-c71e028c8cc0.htm) | Sets ScaleZ for multiple CogoPoints with the same value. |
|  | [SetScaleZ(ObjectId, Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/273920cc-4349-9939-36a3-e9f0c3ce65a5.htm) | Sets ScaleZ for a single CogoPoint. |
|  | [SetShowTooltips(IEnumerableObjectId, Boolean)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4315c67b-ddb5-1314-df5e-8d4855083627.htm) | Sets the ShowTooltips property for multiple CogoPoints with the same value. |
|  | [SetShowTooltips(IEnumerableObjectId, IEnumerableBoolean)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/589c02ab-cbc5-da0e-3b76-fab00754ba9e.htm) | Sets the ShowTooltips property for multiple CogoPoints with different values. |
|  | [SetShowTooltips(ObjectId, Boolean)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/481928af-24cc-18cd-131c-33453f43a11e.htm) | Sets the ShowTooltips property for a single CogoPoint. |
|  | [SetStyleId(IEnumerableObjectId, ObjectId)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/98d229e8-0f8b-e3a9-6ecb-883794228e10.htm) | Sets the StyleId for multiple CogoPoints with the same style. |
|  | [SetStyleId(IEnumerableObjectId, IEnumerableObjectId)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1c3e8125-3786-2378-1d98-20ef0893b8f2.htm) | Sets the StyleId for multiple CogoPoints with different styles. |
|  | [SetStyleId(ObjectId, ObjectId)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/aeb2762b-9269-b0b1-6410-0d23604c5e2f.htm) | Sets the StyleId for a single CogoPoint. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
