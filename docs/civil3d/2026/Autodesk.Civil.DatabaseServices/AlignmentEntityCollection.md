The AlignmentEntity collection class. This class represents the collection of all AlignmentEntity objects that belong to
an Alignment.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>]\
    Autodesk.Civil.DatabaseServicesAlignmentEntityCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class AlignmentEntityCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>],
	IEnumerable<AlignmentEntity>
```

#### VB

```
Public NotInheritable Class AlignmentEntityCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>]
	Implements IEnumerable(Of AlignmentEntity)
```

#### C++

```
public ref class AlignmentEntityCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>],
	IEnumerable<AlignmentEntity^>
```

The AlignmentEntityCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a8b02cad-0961-b00a-6b08-e177e8e99a45.htm) | Gets the number of AlignmentEntity objects in the collection. |
|  | [FirstEntity](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/489d91d9-ccec-3aa1-a392-31123d51feec.htm) | Gets the ID of the first AlignmentEntity in the collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/63f48469-aafd-8455-e8e0-8b91bbeb905f.htm) |  |
|  | [LastEntity](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b0e763d9-3ea9-8cbc-21ca-1b771f98a25d.htm) | Gets the ID of the last AlignmentEntity in the collection. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddFixedCurve(Int32, Point3d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/dda40f49-e290-094f-a9ab-acbf9fb448ae.htm) | Creates an AlignmentArc entity defined by a previous entity and a pass-through point. |
|  | [AddFixedCurve(Point3d, Point3d, Vector3d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/48bb21c9-985f-0169-5574-6934e03a168f.htm) | Creates an AlignmentArc entity defined by an initial pass-through point, a second pass-through point, and a direction at the second pass-through point. |
|  | [AddFixedCurve(Point3d, Point3d, Boolean)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d6f7b947-f8ca-61fe-1ca8-348eb39e4cd3.htm) | Creates an AlignmentArc entity defined by a center point, a pass-through point, and a boolean value that specifies whether the direction is clockwise at the pass-through point. |
|  | [AddFixedCurve(Point3d, Vector3d, Point3d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ba2ba53c-f171-a393-d331-289be9ab75eb.htm) | Creates an AlignmentArc entity defined by an initial pass-through point, a direction at the initial pass-through point, and a second pass-through point. |
|  | [AddFixedCurve(Point3d, Double, Boolean)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/755d531a-3a30-3e98-d537-8ee29feb4aab.htm) | Creates an AlignmentArc entity defined by a center point, radius, and boolean value that specifies whether the direction is clockwise. |
|  | [AddFixedCurve(Int32, Point3d, Point3d, Point3d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/11cf54a0-a009-96fd-01a0-d3554f50b38d.htm) | Creates an AlignmentArc entity defined by a start point, middle point, and end point. |
|  | [AddFixedCurve(Point3d, Point3d, Double, Boolean)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6939b98c-370f-3d6a-99fe-dff08d084017.htm) | Creates an AlignmentArc entity defined by an initial pass-through point, a second pass-through point, the radius, and a boolean specifying whether the curve direction is clockwise. |
|  | [AddFixedCurve(Point3d, Vector3d, Double, Boolean)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5a66e15c-f382-8035-61ce-0d2fc7346126.htm) | Creates an AlignmentArc entity defined by an initial pass-through point, a direction at the second pass-through point, the radius, and a boolean indicating whether the curve direction is clockwise. |
|  | [AddFixedCurve(Int32, Point3d, Point3d, Double, Boolean, Boolean)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/aa578cfc-ff25-b226-13c8-96b8bda10c03.htm) | Creates an AlignmentArc entity defined by an initial pass-through point, a second pass-through point, the radius, a boolean specifying whether the curve direction is clockwise and a boolean specifying whether the AlignmentArc entity is greater than 180 degrees. |
|  | [AddFixedLine(Int32, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/eaca30f6-b935-841b-b2bf-73b6498b8a3b.htm) | Creates an AlignmentLine entity defined by a previous entity ID and a distance value for the new line. |
|  | [AddFixedLine(Point3d, Point3d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fb3232c1-7c74-292b-733f-e4ae0b7ca1f8.htm) | Creates an AlignmentLine entity defined by a start point and an end point. |
|  | [AddFixedLine(Int32, Point3d, Point3d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7a6c4cbf-7130-a567-91d1-6178854c39b9.htm) | Creates an AlignmentLine entity defined by a start point and an end point. |
|  | [AddFixedSpiral(Int32, Point3d, Point3d, Point3d, SpiralType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/132f5e92-cabd-b373-c5e4-c788db152efd.htm) | Creates an AlignmentSpiral entity defined by a previous entity, a start point, a point of intersection, an end point and a spiral curvature type. |
|  | [AddFixedSpiral(Int32, Double, Double, SpiralCurveType, SpiralType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e99d0a2e-2cf7-3314-6df3-85875c8b9c33.htm) | Creates an AlignmentSpiral entity defined by a previous entity, a start point, a point of intersection, a radius, a length, a spiral curvature type and a clockwise indicator. |
|  | [AddFixedSpiral(Int32, Double, Double, Double, SpiralType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4ff31665-3793-33ad-929c-0bc38e685e46.htm) | Creates an AlignmentSpiral entity defined by a previous entity, a start point, a point of intersection, a start radius, an end radius, a length, a spiral definition, and a clockwise indicator. |
|  | [AddFixedSpiral(Int32, Point3d, Point3d, Double, Double, SpiralCurveType, Boolean, SpiralType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/94af9bf8-c3d1-23db-f17c-3e2c3055bbb0.htm) | Creates an AlignmentSpiral entity defined by a previous entity, a start point, a point of intersection, a radius, a length, a spiral curvature type and a clockwise indicator. |
|  | [AddFixedSpiral(Int32, Point3d, Point3d, Double, Double, Double, Boolean, SpiralType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ef5ea838-acae-e0d3-90ca-7b0dd866bb95.htm) | Creates a spiral entity defined by a previous entity, a start point, a point of intersection, a start radius, an end radius, a length, a spiral definition, and a clockwise indicator. |
|  | [AddFloatingArcWithSpiral(Int32, EntityAttachType, Double, SpiralParamType, Double, Point3d, Boolean, SpiralType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/72bc670f-fc87-df49-575f-ad347b5bf17c.htm) | Adds an AlignmentSCS (SC or CS, Float Arc with Spiral) constrained by a spiral parameter, the radius for the circular arc, and a pass-through point for the circular arc. |
|  | [AddFloatingArcWithSpiral(Int32, EntityAttachType, Double, SpiralParamType, Double, Double, Boolean, SpiralType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9ea1cd4f-3333-cf18-4289-f5c0687f73fc.htm) | Add an AlignmentSCS (SC or CS, Float Arc with Spiral) constrained by spiral parameter, the radius for the circular arc, and length of the circular arc. |
|  | [AddFloatingCSS(Int32, Point3d, Point3d, Double, Double, SpiralParamType, SpiralType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/90e51910-aff0-9dd9-d92c-e9f445551324.htm) | Adds an AlignmentSSCSS (Spiral-Spiral-Curve-Spiral-Spiral group) entity constrained by a next entity, spiral3 and spiral4 parameters, two pass through points of the circular arc, and a spiral definition type. |
|  | [AddFloatingCSS(Int32, Double, Point3d, Double, Double, SpiralParamType, SpiralType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4a1d06ce-3907-1473-543e-ae728d118b5c.htm) | Adds an AlignmentSSCSS (Spiral-Spiral-Curve-Spiral-Spiral group) entity constrained by a next entity, spiral3 and spiral4 parameters, radius for circular arc, pass through point of the circular arc, and a spiral definition type. |
|  | [AddFloatingCurve(Int32, Point3d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f60eb537-8793-d4aa-81b8-6d0828ae127d.htm) | Creates an AlignmentArc entity defined by a previous entity, and a pass-through point. |
|  | [AddFloatingCurve(Point3d, Int32)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b0f13dc2-e979-5995-7416-e374a36a6f41.htm) | Creates an AlignmentArc entity defined by a next entity, and a pass-through point. |
|  | [AddFloatingCurve(Int32, Point3d, Vector3d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3cb1de21-c15b-9058-3da4-9d860060ca64.htm) | Creates an AlignmentArc entity defined by a previous entity, a pass-through point, and the direction at the pass-through point. |
|  | [AddFloatingCurve(Point3d, Vector3d, Int32)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/58f16a32-2727-9c32-5b17-e7dfff4e448d.htm) | Creates an AlignmentArc entity defined by a next entity, a pass-through point, and the direction at the pass-through point. |
|  | [AddFloatingCurve(Double, Double, CurveParamType, Boolean, Int32)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8c32450b-3719-7199-25e4-b6ca9540f4dc.htm) | Creates an AlignmentArc entity defined by a next entity, radius, a constraint type and value. |
|  | [AddFloatingCurve(Int32, Point3d, Double, Boolean, CurveType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/295221cd-c362-8653-f5f7-b2f39818b49c.htm) | Creates an AlignmentArc entity defined by a previous entity, a pass-through point, a radius, a boolean value indicating whether or not the curve encompasses more than 180 degrees of a circle, and the curve type. |
|  | [AddFloatingCurve(Int32, Double, Double, CurveParamType, Boolean)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4d422caa-9b58-3b1f-b3e9-7cf42a38cb32.htm) | Creates an AlignmentArc entity defined by a previous entity, radius, a constraint type and value. |
|  | [AddFloatingCurve(Point3d, Double, Boolean, CurveType, Int32)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c9586067-ea0b-401e-aee3-647772f662af.htm) | Creates an AlignmentArc entity defined by a next entity, a pass-through point, a radius, a boolean value indicating whether or not the curve encompasses more than 180 degrees of a circle, and the curve type. |
|  | [AddFloatingLine(Double, Int32)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/403a8ed1-13c4-fe60-776c-583c4ef5eda1.htm) | Creates an AlignmentLine entity defined by a next entity (to which it is tangent) and a length. |
|  | [AddFloatingLine(Int32, Point3d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8fd52bf4-201f-caf9-67a5-3b8a9674385d.htm) | Creates an AlignmentLine entity defined by a previous entity and a pass-through point. |
|  | [AddFloatingLine(Int32, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5a72a220-26d6-2e79-1082-90acfe5c866e.htm) | Creates an AlignmentLine entity defined by a previous entity (to which it is tangent) and a length. |
|  | [AddFloatingLine(Point3d, Int32)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8a909981-f8d9-71ba-d63e-173a372ee524.htm) | Creates an AlignmentLine entity defined by a next entity and a pass-through point. |
|  | [AddFloatingLineWithSpiral(Int32, EntityAttachType, Double, SpiralParamType, Point3d, SpiralType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/64b23c09-e3c1-09a5-73a5-5403e78d4afe.htm) | Adds an AlignmentSTS (ST or TS, Float Line with Spiral) entity constrained by a spiral parameter and pass-through point for the line. |
|  | [AddFloatingLineWithSpiral(Int32, EntityAttachType, Double, SpiralParamType, Double, SpiralType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/21a4182b-bb5d-0c46-f808-e5efa3d92d7d.htm) | Adds an AlignmentSTS (ST or TS, Float Line with Spiral) entity constrained by a spiral parameter and line length. |
|  | [AddFloatingSSC(Int32, Double, Double, SpiralParamType, Point3d, Point3d, SpiralType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b835f591-106b-a906-876b-7010271cc195.htm) | Adds an AlignmentSSCSS (Spiral-Spiral-Curve-Spiral-Spiral group) entity constrained by a previous entity, spiral1 and spiral2 parameters, two pass through points of the circular arc, and a spiral definition type. |
|  | [AddFloatingSSC(Int32, Double, Double, SpiralParamType, Double, Point3d, SpiralType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f84ec68c-3805-3f83-cc5c-148aaaa2c208.htm) | Adds an AlignmentSSCSS (Spiral-Spiral-Curve-Spiral-Spiral group) entity constrained by a previous entity, spiral1 and spiral2 parameters, radius for circular arc, pass through point of the circular arc, and a spiral definition type. |
|  | [AddFloatSpiral(Double, Double, Int32, Boolean, SpiralType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b0d4ddca-1a3c-ef8f-60ff-1361081cbffd.htm) | Creates an AlignmentSpiral entity defined by a radius, a length, a next entity, a clockwise indicator and a spiral definition. |
|  | [AddFloatSpiral(Int32, Double, Double, Boolean, SpiralType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fa04fc89-ef51-04af-0a8c-0e8d6e6d659c.htm) | Creates an AlignmentSpiral entity defined by a previous entity, a radius, a length, a clockwise indicator and a spiral definition. |
|  | [AddFreeCurve(Int32, Int32, Point3d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2a3eb5e6-6c85-d277-ea25-0a5c1f4e9243.htm) | Creates a free (dependent on two other subentities) AlignmentArc entity defined by a previous entity, a next entity, and a pass-through point. |
|  | [AddFreeCurve(Int32, Int32, Double, CurveParamType, Boolean, CurveType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/979457ec-e15a-a89e-ca88-2e4778b464ba.htm) | Creates a free (dependent on two other subentities) arc AlignmentArc defined by a previous entity, a next entity, a constraint type and value, a boolean value specifying whether the curve encompasses more than 180 degrees, and the curve type. |
|  | [AddFreeLine](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4afd4423-e5e0-3cbe-8d4e-d8717c3c759e.htm) | Creates an AlignmentLine entity defined by two successive elements identified by ID. |
|  | [AddFreeSCS](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/75c3365f-995e-c25d-c10e-7aa0442906b1.htm) | Creates a AlignmentSCS (Spiral-Curve-Spiral group) entity defined by a previous entity, a next entity, the 'A' values of two spirals, and the arc radius. |
|  | [AddFreeSCSCS](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/67cb7c32-43d0-d314-3e16-b66f2132e812.htm) | Creates an AlignmentSCSCS (Spiral-Curve-Spiral-Curve-Spiral group) subentity defined by a previous element, a next element, an AeccGeSCSCSConstraints and a spiral definition type . |
|  | [AddFreeSCSS](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/043df0d4-3fb0-91f3-72dc-dc0906d9a1d6.htm) | Creates an AlignmentSCSS (Spiral-Curve-Spiral-ReverseSpiral group) subentity defined by a previous element, a next element, an AeccGeSCSCSConstraints and a spiral definition type . |
|  | [AddFreeSCSSCS](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2ed57223-4f82-d07a-e30b-857d3e539e4e.htm) | Creates an AlignmentSCSSCS (Spiral-Curve-Spiral-Spiral-Curve-Spiral group) subentity defined by a previous element, a next element, an AeccGeSCSCSConstraints and a spiral definition type. |
|  | [AddFreeSpiral](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/059c2224-9c43-60b4-7a6b-e49fa95e6703.htm) | Creates a AlignmentSCS (Spiral-Curve-Spiral group with a curve and a spiral length is 0) entity defined by a previous entity, a next entity, the lengths or A-Value of spiral, and the spiral type and the definition type. |
|  | [AddFreeSSBetweenCurves](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1a1b3962-3e1f-ef74-cfdb-72e5805bdcbe.htm) | Adds an AlignmentSTS (Spiral-Line-Spiral group with the line length is 0) entity constrained by the two spiral parameters. |
|  | [AddFreeSSBetweenTangents](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e20b3091-2543-9445-2563-ae39efa0daa9.htm) | Creates a AlignmentSCS (Spiral-Curve-Spiral groupwith the curve length is 0) entity defined by a previous entity, a next entity, the 'A' value or Length of two spirals. |
|  | [AddFreeSSCS](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b059e7ec-befc-2c50-50f9-721de9f52a0f.htm) | Creates an AlignmentSSCS (ReverseSpiral-Spiral-Curve-Spiral group) subentity defined by a previous element, a next element, an AeccGeSCSCSConstraints and a spiral definition type . |
|  | [AddFreeSSCSS](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2d3dd5f6-738f-3db5-cbc6-8aeb1d7f7f15.htm) | Creates an AlignmentSSCSS (ReverseSpiral-Spiral-Curve-Spiral-ReverseSpiral group) subentity defined by a previous element, a next element, an AeccGeSCSCSConstraints and a spiral definition type . |
|  | [AddFreeSTS(Int32, Int32, Double, SpiralType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d9d2d819-4116-0efe-c8d2-599d95bef672.htm) | Adds an AlignmentSTS (Spiral-Line-Spiral) entity constrained by the line length. |
|  | [AddFreeSTS(Int32, Int32, Double, Double, SpiralParamType, SpiralType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a5a5d858-28b5-efd0-7ac1-94d1e642d74b.htm) | Adds an AlignmentSTS (Spiral-Line-Spiral group) entity constrained by the two spiral parameters. |
|  | [Clear](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0d9b9c4d-cfce-6ef2-a1e5-89bad7792d32.htm) | Removes all alignment entities from the collection. |
|  | [EntityAtId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d0e77ff5-f385-7927-96b4-9020b7379c56.htm) | Returns the AlignmentEntity specified by ID. |
|  | [EntityAtStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5dcf09f8-fcb8-9036-87a0-93a424cb9317.htm) | Gets the AlignmentEntity at a specified Station in the Alignment. |
|  | [GetEntityByOrder](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/aa008e88-010a-0e24-8862-8e39117f8203.htm) | Gets an AlignmentEntity at a specified order index along the alignment path. This function behaves like the GUI in that disconnected alignment entities are not considered. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ac9365cb-a375-b03a-ea30-3de19d9e567f.htm) | Implements the method declared in the IEnumerable<T> interface. This method returns an enumerator for this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/854f689b-fa89-ec9c-142b-a2280959b1f4.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection. |
|  | [Remove](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/61423a9c-4c6b-a2fe-37a2-a6f10c2743a3.htm) | Removes alignment entity from the collection by the specified entity object. |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f999ddd0-6db8-6ab3-7578-40874b76dc9f.htm) | Removes alignment entity from the collection by the specified index. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
